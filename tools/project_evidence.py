"""Responsibility: Load declared project translations, chart inputs and numeric evidence from existing outputs.
Boundaries: No project-specific calculations, analytics execution, discovery, UI runtime or resource publication.
"""
import csv
import re
from decimal import Decimal, InvalidOperation
from pathlib import Path

from markupsafe import Markup
from presentation import dictionaries, static_message, register_message, inert_json
from routing import path_name
from validation import fields, local_file, read_json, require


class ProjectEvidence:
    """One build-local input cache shared by the report and selected-project consumers."""
    def __init__(self, source, record, *, shared=None):
        self.root = Path(source) / record['source_path']
        self.translations = record['translations']
        self.shared = dictionaries() if shared is None else shared
        self.prefix = 'content.' + record['translation_namespace'] + '.'
        meta = record['report']
        fields(meta, {'files', 'charts', 'badges'}, 'report metadata',
               optional={'metrics', 'license_exceptions', 'chart_fallback'})
        require(all(isinstance(meta[k], list) for k in ('files', 'charts', 'badges')), 'Report fields must be lists')
        require(all(isinstance(item, dict) and 'path' in item for item in meta['files']), 'Invalid report file fields')
        self.output_sources = {path_name(item['path']) for item in meta['files']
                               if item.get('role') in ('artifact', 'evidence')}
        self.report_metrics = meta.get('metrics', {})
        require(isinstance(self.report_metrics, dict), 'Report metrics must be a map')
        require(all(isinstance(key, str) and key.startswith(self.prefix)
                    and re.fullmatch(r'[a-z][a-z0-9]*(?:_[a-z0-9]+)*(?:\.[a-z][a-z0-9]*(?:_[a-z0-9]+)*)*', key[len(self.prefix):])
                    for key in self.report_metrics), 'Invalid metric key or metric outside project namespace')
        require(not set(self.report_metrics) & set(self.translations['en']), 'Report metric collides with static translations')
        self.metric_values = {}
        self.charts = {}
        self.specs = {}
        self.outputs = {}
        default_fallback = meta.get('chart_fallback')
        if 'chart_fallback' in meta:
            self.project_message(dictionaries(self.translations, shared=self.shared), default_fallback)
        for item in meta['charts']:
            require(isinstance(item, dict), 'Invalid report chart')
            fields(item, {'id', 'path', 'label'}, 'report chart', optional={'fallback'})
            require('fallback' in item or 'chart_fallback' in meta, 'Missing chart fallback declaration')
            ident, path = item['id'], path_name(item['path'])
            require(isinstance(ident, str) and ident not in self.charts, 'Invalid or duplicate report chart ID')
            require(path.startswith('outputs/figures/') and path.endswith('.json') and '/pt-BR/' not in path, 'Invalid chart specification path')
            self.charts[ident] = {**item, 'fallback': item.get('fallback', default_fallback)}

        if 'showcase' in record:
            require(record['showcase']['chart'] in self.charts, 'Unknown declared showcase chart')

    def showcase(self, ident, messages):
        """Resolve the localized SVG derivatives of one declared native chart."""
        require(ident in self.charts, 'Unknown declared showcase chart')
        item = self.charts[ident]
        path = Path(item['path']).with_suffix('.svg')
        paths = {'en': path.as_posix(), 'pt-BR': (path.parent / 'pt-BR' / path.name).as_posix()}
        for name in paths.values():
            local_file(self.root, name)
        return {'paths': paths, 'label': self.project_message(messages, item['label'])}

    def merge(self, local):
        require(all(not set(entries) & set(local[lang]) for lang, entries in self.translations.items()), 'Report translation collides with generated metadata or another project')
        for lang, entries in self.translations.items():
            local[lang].update(entries)

    def bind_report_metrics(self, local):
        for key in self.report_metrics:
            register_message(local, key, self.metric_value(key),
                             collision='Report metric collides with generated metadata or translations')

    def project_message(self, messages, key):
        require(isinstance(key, str) and (key.startswith(self.prefix) or key.startswith('shared.')), 'Project message outside its namespace')
        return {'key': key, 'text': static_message(messages, key)}

    def chart(self, ident, local, *, messages=None):
        require(ident in self.charts, 'Unknown declared chart: ' + str(ident))
        item = self.charts[ident]
        path = item['path']
        if path not in self.specs:
            source = Path(path)
            variants = {
                'en': read_json(local_file(self.root, path)),
                'pt-BR': read_json(local_file(self.root, (source.parent / 'pt-BR' / source.name).as_posix())),
            }
            for figure in variants.values():
                require(isinstance(figure, dict) and set(figure) == {'data', 'layout'}
                        and isinstance(figure['data'], list) and isinstance(figure['layout'], dict),
                        'Expected native Plotly figure')
                require(figure['layout'].get('paper_bgcolor') == figure['layout'].get('plot_bgcolor') == 'rgba(0,0,0,0)',
                        'Expected transparent native figure')
            self.specs[path] = variants
        messages = dictionaries(local, shared=self.shared) if messages is None else messages
        def message(key):
            return self.project_message(messages, key)
        payload = Markup('<script type="application/json" data-ui-plotly-spec>' +
                         inert_json({'id': ident, **self.specs[path]}) + '</script>')
        return {'id': ident, 'label': message(item['label']),
                'fallback': message(item['fallback']) if item['fallback'] is not None else None,
                'payload': payload,
                'trace_types': {trace.get('type', 'scatter') for figure in self.specs[path].values()
                                for trace in figure['data']}}

    def operand(self, selector):
        require(isinstance(selector, dict), 'Invalid metric selector')
        path = path_name(selector.get('file'))
        require(path.startswith('outputs/') and path in self.output_sources, 'Metric must reference a declared output source')
        file = local_file(self.root, path)
        if path.endswith('.json'):
            fields(selector, {'file', 'keys', 'divisor'}, 'JSON metric selector')
            keys = selector['keys']
            require(isinstance(keys, list) and keys and all(isinstance(k, str) for k in keys), 'Invalid JSON metric keys')
            if path not in self.outputs:
                self.outputs[path] = read_json(file)
            value = self.outputs[path]
            for key in keys:
                require(isinstance(value, dict) and key in value, 'Missing metric key: ' + key)
                value = value[key]
            require(type(value) in (int, float), 'JSON metric must be numeric')
            divisor = selector['divisor']
            require(type(divisor) in (int, float) and divisor > 0, 'Invalid metric divisor')
        elif path.endswith('.csv'):
            fields(selector, {'file', 'match', 'column'}, 'CSV metric selector')
            match, column = selector['match'], selector['column']
            require(isinstance(match, dict) and match and all(isinstance(k,str) and isinstance(v,str) for k,v in match.items()) and isinstance(column,str), 'Invalid CSV selector')
            if path not in self.outputs:
                with file.open(encoding='utf-8', newline='') as stream:
                    reader = csv.DictReader(stream)
                    headers = reader.fieldnames
                    require(headers and all(header.strip() for header in headers) and len(headers) == len(set(headers)), 'Invalid CSV metric headers')
                    self.outputs[path] = list(reader)
            rows = [row for row in self.outputs[path] if all(row.get(k) == v for k,v in match.items())]
            require(len(rows) == 1 and column in rows[0] and rows[0][column] is not None, 'Metric selector must match one CSV value')
            value, divisor = rows[0][column], 1
        else:
            raise ValueError('Metric inputs must be JSON or CSV')
        try:
            number = Decimal(str(value)) / Decimal(str(divisor))
        except (InvalidOperation, ValueError) as exc:
            raise ValueError('Invalid numeric metric value') from exc
        require(number.is_finite(), 'Non-finite metric')
        return number

    def metric_value(self, key):
        """Resolve a declared numeric definition once per project and build."""
        require(isinstance(key, str) and key in self.report_metrics,
                'Unknown declared metric: ' + str(key))
        if key not in self.metric_values:
            self.metric_values[key] = self.metric(self.report_metrics[key])
        return self.metric_values[key]

    def metric(self, item):
        fields(item, {'format', 'decimals', 'operation', 'operands'}, 'numeric metric')
        precision = item['decimals']
        require(type(precision) is int and 0 <= precision <= 6, 'Invalid metric precision')
        op, operands = item['operation'], item['operands']
        require(isinstance(operands, list), 'Metric operands must be a list')
        if op == 'value' and len(operands) == 1 and item['format'] == 'number':
            value = self.operand(operands[0]); text = f'{value:,.{precision}f}'
        elif op == 'relative_change' and len(operands) == 2 and item['format'] == 'signed_percent':
            current, previous = map(self.operand, operands)
            require(previous != 0, 'Relative change denominator must not be zero')
            value = (current / previous - 1) * 100
            text = f'{value:+.{precision}f}%'
        else:
            raise ValueError('Unsupported metric operation or format')
        text = text.replace('-', '−')
        return {'en': text, 'pt-BR': text.translate(str.maketrans(',.', '.,'))}

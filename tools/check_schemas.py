"""Responsibility: Audit formal JSON Schema contracts using an already available Draft 2020-12 validator.
Boundaries: No installation, build-time dependency, file mutation, project discovery or analytical execution.
"""
import argparse
from pathlib import Path
from builder import derive_plan
from catalog import load_registry
from validation import local_file, read_json

ROOT = Path(__file__).resolve().parents[1]


def check(source):
    from jsonschema import Draft202012Validator
    schemas = {}
    for path in sorted((ROOT/'schemas').glob('*.schema.json')):
        schema = read_json(path)
        Draft202012Validator.check_schema(schema)
        schemas[path.name.removesuffix('.schema.json')] = Draft202012Validator(schema)
    expected = {'registry','project','site_plan','project_translations'}
    if set(schemas) != expected:
        raise ValueError('Unexpected formal schema inventory')
    checked=[]
    def verify(name, path):
        data=read_json(path)
        schemas[name].validate(data)
        checked.append(str(path))
        return data
    verify('registry', local_file(source, 'config/registry.json'))
    registry = load_registry(source)
    schemas['site_plan'].validate(derive_plan(registry))
    checked.append('derived site plan (in memory)')
    for record in registry['projects']:
        if not record['published']:
            continue
        meta_path=local_file(source,record['source_path']+'/project.json')
        project=meta_path.parent
        meta=verify('project',meta_path)
        verify('project_translations',local_file(project,'translations.json'))
        for chart in meta['report']['charts']:
            from plotly.graph_objects import Figure
            en = local_file(project, chart['path'])
            pt = local_file(project, (Path(chart['path']).parent / 'pt-BR' / en.name).as_posix())
            for file in (en, pt):
                figure = read_json(file)
                if not isinstance(figure, dict) or set(figure) != {'data', 'layout'}:
                    raise ValueError('Expected native Plotly figure: ' + str(file))
                Figure(figure)
                checked.append(str(file))
    # Negative structural controls. Cross-file semantics remain in domain validators.
    negative_controls = [('registry',{'schema_version':1,'projects':[]}),
                         ('project',{'schema_version':3}),
                         ('project',{'schema_version':1,'name':{'en':'Legacy','pt-BR':'Legado'},'description':{'en':'Legacy','pt-BR':'Legado'},'topic_ids':[],'technologies':[],'documentation':{'en':'README.md','pt-BR':'README.pt-BR.md'},'notebook':None}),
                         ('site_plan',{'schema_version':1,'legal':{},'pages':[]}),
                         ('project_translations',{'en':{'content.title':'x'},'pt-BR':{'content.title':'x'}})]
    for schema, data in negative_controls:
        if schemas[schema].is_valid(data):
            raise ValueError('Schema accepted malformed control: '+schema)
    return {'schemas':len(schemas),'documents':len(checked),'negative_controls':len(negative_controls),'checked':checked}


if __name__=='__main__':
    import json
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source',type=Path,required=True)
    args=parser.parse_args()
    print(json.dumps(check(args.source.resolve()),indent=2,ensure_ascii=False))

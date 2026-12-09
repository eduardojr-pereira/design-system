"""Responsibility: Verify shared notebook and web chart presentation with synthetic figures.
Boundaries: No scientific model execution, browser launch, source writes or network.
"""
import copy
import json
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'tools'))
from plotly_presentation import chart_payload, notebook_figure, prepare_chart_payload


class NotebookPresentationTests(unittest.TestCase):
    def setUp(self):
        self.messages = {'en': {'content.label': 'Series', 'content.axis': 'Time'},
                         'pt-BR': {'content.label': 'Série', 'content.axis': 'Tempo'}}
        self.palettes = {'sample': {'kind': 'categorical', 'light': ['#123456'], 'dark': ['#abcdef']}}
        self.spec = {'figure': {'data': [{'type': 'scatter', 'x': [1, 2], 'y': [3, 4]}], 'layout': {}},
                     'translations': {'layout': {'xaxis.title.text': 'content.axis'},
                                      'traces': [{'index': 0, 'fields': {'name': 'content.label'}}]},
                     'colors': [{'trace': 0, 'path': 'line.color', 'palette': 'sample', 'index': 0}],
                     'palette': 'sample'}

    def test_shared_presentation(self):
        original = copy.deepcopy(self.spec)
        figure, config = notebook_figure('test', self.spec, messages=self.messages, palettes=self.palettes)
        self.assertEqual(list(figure.data[0].x), [1, 2])
        self.assertEqual(list(figure.data[0].y), [3, 4])
        self.assertEqual(figure.data[0].name, 'Series')
        self.assertEqual(figure.data[0].line.color, '#123456')
        self.assertEqual(figure.layout.xaxis.title.text, 'Time')
        self.assertFalse(config['displaylogo'])
        self.assertEqual(self.spec, original)
        kwargs = {k: self.spec[k] for k in ('translations', 'colors', 'palette')}
        kwargs.update(messages=self.messages, palettes=self.palettes)
        raw = prepare_chart_payload('test', self.spec['figure'], **kwargs)
        html = str(chart_payload('test', self.spec['figure'], **kwargs))
        self.assertEqual(json.loads(html.split('>', 1)[1].rsplit('</script>', 1)[0]), raw)

    def test_explicit_theme_and_locale(self):
        fig, _ = notebook_figure('test', self.spec, messages=self.messages, palettes=self.palettes,
                                 locale='pt-BR', theme='dark')
        self.assertEqual(fig.data[0].name, 'Série')
        self.assertEqual(fig.data[0].line.color, '#abcdef')
        self.assertEqual(fig.layout.xaxis.title.text, 'Tempo')

    def test_invalid_binding_fails(self):
        self.spec['translations']['layout']['xaxis.range'] = 'content.axis'
        with self.assertRaises(ValueError):
            notebook_figure('test', self.spec, messages=self.messages, palettes=self.palettes)


if __name__ == '__main__':
    unittest.main(verbosity=2)

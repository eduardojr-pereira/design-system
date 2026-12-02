"""Responsibility: Audit formal JSON Schema contracts using an already available Draft 2020-12 validator.
Boundaries: No installation, build-time dependency, file mutation, project discovery or analytical execution.
"""
import argparse
from pathlib import Path
from validation import local_file, read_json

ROOT = Path(__file__).resolve().parents[1]


def check(source, plan_path=None):
    from jsonschema import Draft202012Validator
    schemas = {}
    for path in sorted((ROOT/'schemas').glob('*.schema.json')):
        schema = read_json(path)
        Draft202012Validator.check_schema(schema)
        schemas[path.name.removesuffix('.schema.json')] = Draft202012Validator(schema)
    expected = {'registry','project','site_plan','project_translations','chart'}
    if set(schemas) != expected:
        raise ValueError('Unexpected formal schema inventory')
    checked=[]
    def verify(name, path):
        data=read_json(path)
        schemas[name].validate(data)
        checked.append(str(path))
        return data
    registry=verify('registry',local_file(source,'config/projects.json'))
    verify('site_plan',plan_path if plan_path is not None else local_file(source,'config/site-plan.json'))
    for record in registry['projects']:
        meta_path=local_file(source,record['path']+'/project.json')
        project=meta_path.parent
        meta=verify('project',meta_path)
        if meta['schema_version']==2:
            verify('project_translations',local_file(project,'translations.json'))
            for chart in meta['report']['charts']:
                verify('chart',local_file(project,chart['path']))
    # Negative structural controls. Cross-file semantics remain in domain validators.
    for schema, data in [('registry',{'schema_version':1,'projects':[]}),
                         ('project',{'schema_version':2}),
                         ('site_plan',{'schema_version':1,'legal':{},'pages':[]}),
                         ('project_translations',{'en':{'content.title':'x'},'pt-BR':{'content.title':'x'}}),
                         ('chart',{'figure':{'data':[]},'translations':{},'colors':[],'palette':None})]:
        if schemas[schema].is_valid(data):
            raise ValueError('Schema accepted malformed control: '+schema)
    return {'schemas':len(schemas),'documents':len(checked),'negative_controls':5,'checked':checked}


if __name__=='__main__':
    import json
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source',type=Path,required=True)
    parser.add_argument('--plan',type=Path)
    args=parser.parse_args()
    print(json.dumps(check(args.source.resolve(),args.plan),indent=2,ensure_ascii=False))

"""Responsibility: Select, validate and copy a single canonical runtime resource tree for a static artifact.
Boundaries: No route policy, UI state, template rendering, repository checkout, arbitrary project data or deployment.
"""
from pathlib import Path
import posixpath
import re
from validation import local_file, read_json, fields, require
from hashlib import sha256
from routing import path_name
from badge_catalog import load_catalog
from institutional import institutional_data, institutional_media_paths, institutional_cv_paths

ROOT = Path(__file__).resolve().parents[1]
PLOTLY_RUNTIME = "assets/vendor/plotly/plotly.min.js"

_SHELL_IMAGES = {"logo_src": "logos/logo_initials.png", "favicon_src": "logos/favicon.png", "webclip_src": "logos/webclip.png"}

def shell_images(asset_root):
    asset = path_name(asset_root)
    return {key: asset + "/" + path_name(name) for key, name in _SHELL_IMAGES.items()}


def open_graph_image(brand, kind, project=None):
    config = brand['open_graph']
    fields(config, {
        'landing_description', 'landing_image',
        'default_image', 'project_images'
    }, 'Open Graph configuration')
    require(isinstance(config['project_images'], dict),
            'Invalid Open Graph project mapping')
    for key in config['project_images']:
        require(re.fullmatch(
            r'[a-z0-9]+(?:_[a-z0-9]+)*', key
        ) is not None, 'Invalid Open Graph project ID')
    if kind == 'landing':
        return config['landing_image']
    return config['project_images'].get(project, config['default_image'])


def jpeg_dimensions(raw):
    """Read JPEG frame dimensions without additional dependencies."""
    require(raw.startswith(b'\xff\xd8') and raw.endswith(b'\xff\xd9'),
            'Invalid JPEG signature')
    offset = 2
    while offset < len(raw):
        require(raw[offset] == 255, 'Invalid JPEG marker')
        while offset < len(raw) and raw[offset] == 255:
            offset += 1
        require(offset < len(raw), 'Truncated JPEG')
        marker = raw[offset]
        offset += 1
        require(marker not in (0, 0xd9, 0xda),
                'JPEG frame header missing')
        require(offset + 2 <= len(raw), 'Truncated JPEG segment')
        length = int.from_bytes(raw[offset:offset+2], 'big')
        require(length >= 2 and offset + length <= len(raw),
                'Invalid JPEG segment length')
        if marker in (0xc0, 0xc1, 0xc2):
            require(length >= 8, 'Invalid JPEG frame')
            height = int.from_bytes(raw[offset+3:offset+5], 'big')
            width = int.from_bytes(raw[offset+5:offset+7], 'big')
            return width, height
        offset += length
    raise ValueError('JPEG frame header missing')


def open_graph_paths(root, brand, selected):
    if not selected:
        return []
    config = brand['open_graph']
    allowed = {
        config['landing_image'], config['default_image'],
        *config['project_images'].values()
    }
    entries = read_json(
        local_file(root, 'assets/media_provenance.json')
    )['assets']
    result = sorted(set(selected))
    for name in result:
        require(name in allowed and re.fullmatch(
            r'assets/open_graph/og_[a-z0-9]+(?:_[a-z0-9]+)*\.jpg',
            name
        ) is not None, 'Invalid Open Graph resource')
        raw = local_file(root, name).read_bytes()
        require(jpeg_dimensions(raw) == (1200, 630),
                'Open Graph images must be 1200 x 630')
        require(name in entries and
                entries[name]['sha256'] == sha256(raw).hexdigest(),
                'Open Graph provenance mismatch')
    return result


def resource_paths(root=ROOT, *, plotly_runtime=False, landing=False, badges=(), report_badges=(), brand_data=None, institutional=None, cv_paths=None, badge_data=None, ui_data=None, open_graph=()):
    """Select resources with independent validation for public callers."""
    return _resource_paths(root, plotly_runtime=plotly_runtime, landing=landing, badges=badges, report_badges=report_badges, brand_data=brand_data, institutional=institutional, cv_paths=cv_paths, badge_data=badge_data, ui_data=ui_data, open_graph=open_graph)


def _resource_paths(root=ROOT, *, plotly_runtime=False, landing=False, badges=(), report_badges=(), brand_data=None, institutional=None, cv_paths=None, badge_data=None, ui_data=None, open_graph=(), institutional_validated=False):
    """Internal selection; only the Builder may reuse validated landing media."""
    require(not institutional_validated or (landing and institutional is not None),
            "Validated institutional media requires prepared landing content")
    root = Path(root)
    ui = read_json(local_file(root, 'config/ui.json')) if ui_data is None else ui_data
    brand = read_json(local_file(root, 'config/brand.json')) if brand_data is None else brand_data
    asset = path_name(brand['asset_root'])
    # Institutional builds include both declared legal destinations.
    conditional = [ui['conditional'][name] for name in ('landing', 'legal')] if landing else []
    styles = ui['styles'] + [name for spec in conditional for name in spec['styles']]
    paths = styles + ui['head_scripts'] + ui['defer_scripts'] + [name for spec in conditional for name in spec['defer_scripts']]
    if len(paths) != len(set(paths)):
        raise ValueError('Duplicate canonical dependencies')
    for name in paths:
        path_name(name)
        if not (name.startswith('styles/') and name.endswith('.css') or name.startswith('scripts/') and name.endswith('.js')):
            raise ValueError(f'Unexpected dependency: {name}')
    # Runtime paths declared by the canonical manifest, plus the shell's identity images.
    lottie = ui['lottie']
    runtime = [lottie['runtime'], ui['plotly']['locale']]
    for spec in lottie['animations'].values():
        runtime.extend([spec['file']] if 'file' in spec else spec['variants'].values())
    paths.extend(shell_images(asset).values())
    paths.extend(open_graph_paths(root, brand, open_graph))
    for name in runtime:
        paths.append(asset + '/' + path_name(name))
    # Discover local CSS dependencies (currently fonts); their notices are in the consolidated licenses.
    for name in styles:
        css = local_file(root, name).read_text(encoding='utf-8')
        for raw in re.findall(r'url\(\s*([^)]*?)\s*\)', css):
            ref = raw.strip().strip('"\'')
            if not ref or ref.startswith('#'):
                continue
            if ref.startswith('data:'):
                continue
            target = posixpath.normpath(posixpath.join(posixpath.dirname(name), ref))
            path_name(target)
            if not target.startswith(asset + '/'):
                raise ValueError(f'CSS resource outside canonical assets: {name}: {ref}')
            paths.append(target)
    paths += ['LICENSE.md', 'LICENSE.pt-BR.md']
    if plotly_runtime:
        paths.append(PLOTLY_RUNTIME)
    if landing:
        data = institutional_data(root) if institutional is None else institutional
        paths.extend(sorted(data['media'].values()) if institutional_validated
                     else institutional_media_paths(root, data))
        paths.extend((institutional_cv_paths(root, data) if cv_paths is None else cv_paths).values())
        permitted = {e[k] for e in (load_catalog(root) if badge_data is None else badge_data)['entries'] if e['category'] == 'technologies' for k in ('path','monochrome_path')}
        if not set(badges).issubset(permitted):
            raise ValueError('Unexpected landing badge')
        paths.extend(badges)
    elif badges:
        raise ValueError('Landing badge selection requires landing content')
    if report_badges:
        permitted = {e[k] for e in (load_catalog(root) if badge_data is None else badge_data)['entries'] for k in ('path','monochrome_path')}
        if not set(report_badges).issubset(permitted):
            raise ValueError('Unexpected report badge')
        paths.extend(report_badges)
    result = sorted(set(paths))
    for name in result:
        local_file(root, name)
    return result


def copy_resources(output, root=ROOT, paths=None, *, plotly_runtime=False, landing=False, badges=(), report_badges=(), brand_data=None, institutional=None, cv_paths=None, badge_data=None, ui_data=None, open_graph=()):
    allowed = resource_paths(root, plotly_runtime=plotly_runtime, landing=landing, badges=badges, report_badges=report_badges, brand_data=brand_data, institutional=institutional, cv_paths=cv_paths, badge_data=badge_data, ui_data=ui_data, open_graph=open_graph)
    paths = allowed if paths is None else list(paths)
    if len(paths) != len(set(paths)) or not set(paths).issubset(allowed):
        raise ValueError("Unexpected or duplicate canonical resource")
    return _copy_selected_resources(output, root, paths)


def _copy_selected_resources(output, root, paths):
    """Transfer only an internally selected allowlist; recheck file and destination safety."""
    paths = list(paths)
    require(len(paths) == len(set(paths)), 'Duplicate canonical resource')
    output = Path(output).absolute()
    if not output.is_dir() or any(p.is_symlink() for p in (output, *output.parents)):
        raise ValueError(f'Unsafe resource output: {output}')
    transfers = []
    for name in paths:
        source = local_file(Path(root), path_name(name))
        dest = output / 'shared' / name
        for parent in dest.parents:
            if parent.is_symlink() or (parent.exists() and not parent.is_dir()):
                raise ValueError(f'Unsafe resource destination parent: {parent}')
        if dest.is_symlink():
            raise ValueError(f'Symlink resource destination: {dest}')
        if dest.exists():
            raise FileExistsError(dest)
        transfers.append((source, dest))
    # All destinations are checked before writing any resource.
    for source, dest in transfers:
        dest.parent.mkdir(parents=True, exist_ok=True)
        with dest.open('xb') as stream:
            stream.write(source.read_bytes())
    return {'shared/' + name for name in paths}

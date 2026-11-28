"""Responsibility: Load canonical institutional page content and validate declared institutional media.
Boundaries: No project evidence, catalog discovery, rendering, runtime state or publication.
"""
from pathlib import PurePosixPath
from validation import fields, read_json, require, local_file


def institutional_data(root):
    data = read_json(local_file(root, 'config/institutional.json'))
    fields(data, {'schema_version', 'copy', 'about', 'media', 'outlines', 'page_title', 'legal'}, 'institutional content')
    require(type(data['schema_version']) is int and data['schema_version'] == 1, 'Unsupported institutional content')
    fields(data['legal'], {'privacy', 'terms'}, 'institutional legal content')
    for page in data['legal'].values():
        fields(page, {'title', 'sections'}, 'institutional legal page')
    return data


def institutional_media_paths(root, data):
    media = data['media']
    fields(media, {'portrait', 'video', 'poster', 'contact_base', 'contact_lit', 'about_journey', 'about_approach', 'about_knowledge', 'ufv_crest', 'puc_crest_light', 'puc_crest_dark'}, 'institutional media')
    for key, path in media.items():
        require(isinstance(path, str), 'Invalid institutional media path')
        category = 'assets/videos/' if key == 'video' else 'assets/logos/academic/' if 'crest' in key else 'assets/images/'
        suffixes = {'.mp4'} if key == 'video' else {'.png', '.jpg', '.webp'}
        require(path.startswith(category) and len(PurePosixPath(path).parts) == len(PurePosixPath(category).parts) + 1 and PurePosixPath(path).suffix in suffixes, 'Unsafe institutional media')
        local_file(root, path)
    require(len(set(media.values())) == len(media), 'Duplicate institutional media')
    return sorted(media.values())

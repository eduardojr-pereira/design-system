"""Responsibility: Manage canonical badge metadata, active IDs and technology ordering.
Boundaries: No SVG generation, page building, language/theme preference or publication.
"""
import re
from pathlib import Path
from validation import read_json

ROOT = Path(__file__).resolve().parents[1]
CATEGORIES = frozenset({'technologies', 'licenses'})

def load_catalog(root=ROOT):
    data = read_json(Path(root) / 'config/badges.json')
    ids = set()
    for e in data['entries']:
        ident, category = e['id'], e['category']
        if not re.fullmatch(r'[a-z0-9_]+', ident) or ident in ids:
            raise ValueError(f'Invalid or duplicate badge ID: {ident}')
        if category not in CATEGORIES or not isinstance(e['label'], str) or not e['label'].strip():
            raise ValueError(f'Invalid badge category or label: {ident}')
        if set(e) - {'id', 'category', 'label', 'note', 'rights_review'}:
            raise ValueError(f'Unexpected badge metadata: {ident}')
        if category == 'licenses':
            e['path'] = f'assets/badges/licenses/{ident}.svg'
        ids.add(ident)
    return data

def technology_ids(ids, catalog=None):
    """Deduplicate stable IDs, preserving declared order."""
    entries = {e['id']: e for e in (load_catalog() if catalog is None else catalog)['entries']}
    unique = list(dict.fromkeys(ids))
    for ident in unique:
        if ident not in entries or entries[ident]['category'] != 'technologies':
            raise ValueError(f'Unknown technology: {ident}')
    return unique

def active_entry(ident, catalog=None):
    entries = {e['id']: e for e in (load_catalog() if catalog is None else catalog)['entries']}
    if ident not in entries:
        raise ValueError(f'Unknown catalog entry: {ident}')
    return entries[ident]

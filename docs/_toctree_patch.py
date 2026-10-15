"""Sphinx extension: mark the first item of every toctree with a CSS class.

Monkeypatches Sphinx's toctree resolution so that the first item of every
toctree (at every nesting level, including sub-toctrees that Sphinx
flattens into a shared parent <ul>) gets a 'toctree-first-item' class.
This lets CSS draw a separator before each toctree's first entry, even
when sibling toctrees share one <ul> (which Sphinx does for anything
below the root page's toctrees).
"""

import sphinx.environment.adapters.toctree as _toctree_adapter

_original_entries_from_toctree = _toctree_adapter._entries_from_toctree


def _entries_from_toctree_with_first_item_class(
    env, prune, titles_only, collapse, includehidden, tags,
    toctree_ancestors, included, excluded, toctreenode, parents,
    subtree=False,
):
    result = _original_entries_from_toctree(
        env, prune, titles_only, collapse, includehidden, tags,
        toctree_ancestors, included, excluded, toctreenode, parents,
        subtree,
    )
    if result:
        if subtree:
            first_item = result[0]
        else:
            first_item = result[0].children[0] if result[0].children else None
        if first_item is not None and 'toctree-first-item' not in first_item['classes']:
            first_item['classes'].append('toctree-first-item')
    return result


def setup(app):
    _toctree_adapter._entries_from_toctree = _entries_from_toctree_with_first_item_class
    return {"parallel_read_safe": True, "parallel_write_safe": True}

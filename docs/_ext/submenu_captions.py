from functools import wraps

from bs4 import BeautifulSoup
from sphinx import addnodes


def setup(app):
    app.connect("html-page-context", _wrap_toctree, priority=400)
    return {"parallel_read_safe": True, "parallel_write_safe": True}


def _wrap_toctree(app, pagename, templatename, context, doctree):
    original_toctree = context.get("toctree")
    if not callable(original_toctree):
        return

    @wraps(original_toctree)
    def toctree_with_captions(*args, **kwargs):
        titles_only = kwargs.get(
            "titles_only", args[1] if len(args) > 1 else False
        )
        if titles_only is not True:
            return original_toctree(*args, **kwargs)

        includehidden = kwargs.get(
            "includehidden", args[3] if len(args) > 3 else False
        )
        navigation = original_toctree(*args, **kwargs)
        return _insert_captions(app, pagename, navigation, includehidden)

    context["toctree"] = toctree_with_captions


def _insert_captions(app, pagename, navigation, includehidden):
    soup = BeautifulSoup(navigation, "html.parser")
    env = app.env

    for docname, doctree in env.tocs.items():
        if docname == app.config.root_doc:
            continue

        groups = []
        for node in doctree.findall(addnodes.toctree):
            if node["hidden"] and not includehidden:
                continue
            groups.append((node, list(node["entries"])))

        if not any(node["caption"] and entries for node, entries in groups):
            continue

        expected_href = _navigation_href(app, pagename, docname)
        matches = []
        for item in soup.find_all("li"):
            link = item.find("a", recursive=False)
            if link is not None and link.get("href") == expected_href:
                matches.append(item)
        if len(matches) != 1:
            continue

        submenu = matches[0].find("ul", recursive=False)
        if submenu is None:
            continue
        items = submenu.find_all("li", recursive=False)
        flattened_entries = [
            entry for node, entries in groups for entry in entries
        ]
        if len(items) != len(flattened_entries):
            continue

        aligned = True
        for item, (title, target) in zip(items, flattened_entries):
            link = item.find("a", recursive=False)
            if link is None:
                aligned = False
                break
            expected = (
                _navigation_href(app, pagename, target)
                if target in env.all_docs
                else target
            )
            if link.get("href") != expected:
                aligned = False
                break
        if not aligned:
            continue

        offset = 0
        for node, entries in groups:
            if node["caption"] and entries:
                group_end = items[offset + len(entries) - 1]
                group_end["class"] = group_end.get("class", []) + [
                    "submenu-caption-group-end"
                ]
                caption_item = soup.new_tag("li", attrs={"class": "toctree-caption"})
                caption = soup.new_tag(
                    "p", attrs={"class": "caption", "role": "heading"}
                )
                caption_text = soup.new_tag("span", attrs={"class": "caption-text"})
                caption_text.string = node["caption"]
                caption.append(caption_text)
                caption_item.append(caption)
                items[offset].insert_before(caption_item)
            offset += len(entries)

    return str(soup)


def _navigation_href(app, pagename, docname):
    if pagename == docname:
        return "#"
    return app.builder.get_relative_uri(pagename, docname)

import os
from importlib.metadata import version
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from types import SimpleNamespace
from unittest.mock import Mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "docs" / "_ext"))

from bs4 import BeautifulSoup

from submenu_captions import setup


FIXTURE = Path(__file__).parent / "fixtures" / "submenu_captions"
SPECIFIED_STACK = {
    "sphinx": "7.4.7",
    "canonical-sphinx": "0.7.1",
    "furo": "2025.12.19",
}
PAGES = {
    "html": (
        "index.html",
        "nested/index.html",
        "nested/child/deep.html",
        "unrelated.html",
    ),
    "dirhtml": (
        "index.html",
        "nested/index.html",
        "nested/child/deep/index.html",
        "unrelated/index.html",
    ),
}


def parse_page(output, relative_path):
    return BeautifulSoup((output / relative_path).read_text(), "html.parser")


class SubmenuCaptionBuildTests(unittest.TestCase):
    def setUp(self):
        for distribution, expected_version in SPECIFIED_STACK.items():
            self.assertEqual(version(distribution), expected_version)

    def build(self, builder, captions=True):
        temporary_directory = tempfile.TemporaryDirectory()
        self.addCleanup(temporary_directory.cleanup)
        output = Path(temporary_directory.name) / builder
        environment = os.environ.copy()
        if not captions:
            environment["SUBMENU_CAPTIONS_DISABLE"] = "1"
        result = subprocess.run(
            [
                sys.executable,
                "-m",
                "sphinx",
                "-b",
                builder,
                "-W",
                "--keep-going",
                "-d",
                str(output / ".doctrees"),
                str(FIXTURE),
                str(output),
            ],
            capture_output=True,
            text=True,
            env=environment,
        )
        self.assertEqual(
            result.returncode,
            0,
            msg=f"Sphinx stdout:\n{result.stdout}\nSphinx stderr:\n{result.stderr}",
        )
        return output

    def test_complete_caption_groups_are_static_and_ordered_on_every_page(self):
        expected_groups = {
            "Nested index": (
                ["First group", "Shared caption", "Shared caption", "Hidden group"],
                [
                    ("caption", "First group"),
                    ("link", "Nested leaf"),
                    ("link", "Custom direct title"),
                    ("caption", "Shared caption"),
                    ("link", "Child index"),
                    ("link", "Canonical"),
                    ("link", "Uncaptioned leaf"),
                    ("link", "Nested leaf"),
                    ("caption", "Shared caption"),
                    ("link", "After uncaptioned"),
                    ("caption", "Hidden group"),
                    ("link", "Hidden leaf"),
                ],
            ),
            "Child index": (
                ["Child caption"],
                [("caption", "Child caption"), ("link", "Deep descendant")],
            ),
            "Sibling index": (
                ["Sibling caption"],
                [("caption", "Sibling caption"), ("link", "Sibling leaf")],
            ),
        }

        for builder, relative_paths in PAGES.items():
            output = self.build(builder)
            for relative_path in relative_paths:
                with self.subTest(builder=builder, page=relative_path):
                    soup = parse_page(output, relative_path)
                    sidebar = soup.select_one(".sidebar-tree")
                    self.assertIsNotNone(sidebar)
                    generated_captions = sidebar.select("li.toctree-caption")
                    self.assertEqual(len(generated_captions), 6)
                    self.assertEqual(
                        len(
                            sidebar.find_all(
                                "span", class_="caption-text", string="Root control"
                            )
                        ),
                        1,
                    )
                    self.assertFalse(
                        sidebar.find_all(
                            "span", class_="caption-text", string="Empty group"
                        )
                    )

                    for owning_title, (captions, entries) in expected_groups.items():
                        owning_link = next(
                            link
                            for link in sidebar.find_all("a")
                            if link.get_text(strip=True) == owning_title
                        )
                        owning_item = owning_link.find_parent("li")
                        submenu = owning_item.find("ul", recursive=False)
                        self.assertIsNotNone(submenu)

                        caption_items = [
                            item
                            for item in submenu.find_all("li", recursive=False)
                            if "toctree-caption" in item.get("class", [])
                        ]
                        self.assertEqual(
                            [item.get_text(strip=True) for item in caption_items],
                            captions,
                        )

                        actual_entries = []
                        for item in submenu.find_all("li", recursive=False):
                            if "toctree-caption" in item.get("class", []):
                                actual_entries.append(
                                    ("caption", item.get_text(strip=True))
                                )
                                self.assertNotIn("current", item.get("class", []))
                                self.assertNotIn(
                                    "current-page", item.get("class", [])
                                )
                                self.assertIsNone(item.find("a"))
                                self.assertIsNone(item.find("ul"))
                                self.assertIsNone(item.find("input"))
                                self.assertIsNone(item.find("label"))
                                caption = item.find("p", recursive=False)
                                self.assertEqual(caption.get("class"), ["caption"])
                                self.assertEqual(caption.get("role"), "heading")
                                self.assertEqual(
                                    caption.find("span").get("class"),
                                    ["caption-text"],
                                )
                            else:
                                link = item.find("a", recursive=False)
                                self.assertIsNotNone(link)
                                actual_entries.append(
                                    ("link", link.get_text(strip=True))
                                )
                        self.assertEqual(actual_entries, entries)

    def test_existing_navigation_and_article_output_match_native_baseline(self):
        for builder, relative_paths in PAGES.items():
            actual_output = self.build(builder)
            baseline_output = self.build(builder, captions=False)
            for relative_path in relative_paths:
                with self.subTest(builder=builder, page=relative_path):
                    actual = parse_page(actual_output, relative_path)
                    baseline = parse_page(baseline_output, relative_path)
                    actual_sidebar = actual.select_one(".sidebar-tree")
                    baseline_sidebar = baseline.select_one(".sidebar-tree")

                    def links(sidebar):
                        return [
                            (
                                link.get_text(strip=True),
                                link.get("href"),
                                link.get("class"),
                                link.get("aria-current"),
                            )
                            for link in sidebar.find_all("a")
                        ]

                    def native_items(sidebar):
                        return [
                            (item.get("class"), item.get("aria-current"))
                            for item in sidebar.find_all("li")
                            if "toctree-caption" not in item.get("class", [])
                        ]

                    def controls(sidebar):
                        return [
                            (control.name, control.attrs)
                            for control in sidebar.select("input, label")
                        ]

                    self.assertEqual(links(actual_sidebar), links(baseline_sidebar))
                    self.assertEqual(
                        native_items(actual_sidebar), native_items(baseline_sidebar)
                    )
                    self.assertEqual(controls(actual_sidebar), controls(baseline_sidebar))
                    self.assertEqual(
                        len(actual_sidebar.find_all("ul")),
                        len(baseline_sidebar.find_all("ul")),
                    )
                    self.assertEqual(
                        [
                            str(caption)
                            for caption in actual_sidebar.find_all(
                                "p", class_="caption", recursive=False
                            )
                        ],
                        [
                            str(caption)
                            for caption in baseline_sidebar.find_all(
                                "p", class_="caption", recursive=False
                            )
                        ],
                    )
                    self.assertEqual(
                        str(actual.select_one("article")),
                        str(baseline.select_one("article")),
                    )


class SubmenuCaptionCallableTests(unittest.TestCase):
    def setUp(self):
        self.app = SimpleNamespace(
            env=SimpleNamespace(tocs={}),
            config=SimpleNamespace(root_doc="index"),
            connect=Mock(),
        )
        setup(self.app)
        self.app.connect.assert_called_once()
        event, handler = self.app.connect.call_args.args
        self.assertEqual(event, "html-page-context")
        self.assertEqual(self.app.connect.call_args.kwargs["priority"], 400)
        self.handler = handler

    def wrap(self, original):
        context = {"toctree": original}
        self.handler(self.app, "index", "page.html", context, None)
        return context["toctree"]

    def test_non_navigation_call_delegates_unchanged(self):
        original_result = "<ul>original</ul>"
        original = Mock(return_value=original_result)
        wrapped = self.wrap(original)

        result = wrapped(collapse=False, titles_only=False, maxdepth=2)

        self.assertIs(result, original_result)
        original.assert_called_once_with(collapse=False, titles_only=False, maxdepth=2)

    def test_navigation_call_invokes_original_exactly_once_with_all_arguments(self):
        original = Mock(return_value="<ul></ul>")
        wrapped = self.wrap(original)

        result = wrapped(False, True, -1, True)

        self.assertEqual(result, "<ul></ul>")
        original.assert_called_once_with(False, True, -1, True)


if __name__ == "__main__":
    unittest.main()

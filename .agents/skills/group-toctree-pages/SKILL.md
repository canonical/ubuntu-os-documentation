---
name: group-toctree-pages
description: Move selected direct page entries from a Sphinx/MyST index toctree into a new subfolder, create a simple index preserving their captions and order, and add the new index at the top of the parent's More toctree. Use when the user supplies an index file, selected toctree lines, and a new folder name.
---

# Group toctree pages into a folder

Use this skill for the documentation reorganization that separates directly included pages from subfolder indexes.

## Required inputs

Obtain these inputs from the user's message and attached selection:

- The parent index file.
- The exact line range or selected toctree items.
- The display name for the new folder.

Treat the selection as authoritative. Move only the selected page entries, including when the selection is a single line or only part of a toctree. If the user asks only for naming advice, do not change files until they confirm a name.

## Procedure

1. Read the parent index and identify the toctree block containing each selected entry.
2. Record each selected entry's complete text, toctree options, caption, and relative order. Preserve custom entry titles such as `Title <document-target>` when present.
3. Convert the supplied folder name to lowercase kebab-case for the directory, anchor, and toctree path. For example:
   - `Guided installation` becomes `guided-installation`.
   - `Screen` becomes `screen`.
4. Create the new directory inside the parent index's directory.
5. Move each selected source page into the new directory without changing its contents. Resolve targets relative to the parent index and append `.md` when the toctree target omits the extension.
6. Create `<new-directory>/index.md` using the template below. Include only the selected entries, preserving their original toctree order, captions, options, and entry order.
   - If the selection contains complete toctrees, reproduce those toctrees in the new index.
   - If the selection contains only part of a toctree, create a toctree with the same options and caption containing only the selected entries.
   - Do not copy the parent's tags, metadata, introductory text, or in-page links.
7. Edit the parent index:
   - Remove the selected entries from their original toctrees.
   - Remove any original toctree left empty by the move.
   - Add `<new-directory>/index` as the **first entry in the parent's `More` toctree**.
   - Do not put the new index entry in the original Diátaxis-captioned toctree.
   - If the `More` toctree is the parent's only remaining toctree after these edits, remove its `:caption: More` line. Keep the caption when any other toctree remains.
   - Preserve all unselected entries, their order, and their captions, subject to the preceding rule.
8. Leave the parent's body, including its in-page `{ref}` links, unchanged.

If the parent has no `More` toctree, ask where to place the new index rather than inventing a different structure.

## New index template

```md
(<folder-slug>)=
# <Supplied Folder Name>

:::{toctree}
:hidden:
:titlesonly:
:caption: <Original Caption>

<selected-entry-1>
<selected-entry-2>
:::
```

Repeat the toctree block for each represented caption, preserving the original block order. Use the supplied folder name's title casing for the heading; use the kebab-case slug for the anchor.

## Parent placement example

Given remaining direct entries and an existing `More` group:

```md
:::{toctree}
:hidden:
:titlesonly:
:caption: Explanation

remaining-page
:::

:::{toctree}
:hidden:
:titlesonly:
:caption: More

existing-section/index
:::
```

Add the new folder at the top of `More`:

```md
:::{toctree}
:hidden:
:titlesonly:
:caption: Explanation

remaining-page
:::

:::{toctree}
:hidden:
:titlesonly:
:caption: More

new-section/index
existing-section/index
:::
```

When the `More` toctree is the only one left on the parent index, remove its caption:

```md
:::{toctree}
:hidden:
:titlesonly:

new-section/index
existing-section/index
:::
```

## Boundaries

- Do not move adjacent or unselected pages.
- Do not edit the moved pages' contents.
- Do not change named `{ref}` links; their anchors move with the pages.
- Do not add redirects, tags, descriptions, or other extras unless the user asks.
- Do not consolidate the parent's toctrees unless the user asks. Remove the `More` caption only when it is the parent's sole remaining toctree; otherwise, preserve it.
- Do not stage or commit changes unless the user explicitly requests it.

## Validation

1. Run `git --no-pager diff --check` from the repository root.
2. Inspect the parent index and new index to confirm captions, entry order, and placement at the top of `More`. Confirm that the parent's `More` caption is removed if and only if no other toctree remains.
3. Check `git --no-optional-locks status --short` for unintended files.
4. Search for references to the moved document names. Named `{ref}` links require no changes. Report any path-based `{doc}` or relative links affected by the move rather than silently making unrelated edits.
5. Run the Sphinx build only when a working build environment is already available. Otherwise, state that the build was not run.

## Reference commits

- `83ef589` shows the overall folder, page-move, and simple-index pattern.
- `b0cad10` is authoritative for placing the new index entry at the top of the parent's `More` toctree rather than inside the original captioned toctree.
- `bae2f9b` is authoritative for removing the `More` caption when it is the parent's only remaining toctree.

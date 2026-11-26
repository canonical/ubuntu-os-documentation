# Nested index

```{toctree}
:caption: First group
:titlesonly:

leaf
Custom direct title <direct>
```

```{toctree}
:caption: Shared caption
:titlesonly:

child/index
Canonical <https://canonical.com>
```

```{toctree}
:titlesonly:

uncaptioned
leaf
```

```{toctree}
:caption: Shared caption
:titlesonly:

after-uncaptioned
```

```{toctree}
:caption: Hidden group
:hidden:
:titlesonly:

hidden-leaf
```

```{toctree}
:caption: Empty group
:titlesonly:

```

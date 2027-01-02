# Django Easy Icons

Django Easy Icons turns a logical icon name into icon markup. You write `{% icon "home" %}` in a template, or `icon("home")` in Python, and the package looks the name up in your settings and renders it from an SVG file, an icon font or an SVG sprite sheet. Changing icon set means changing the settings, not the templates. The package ships no icons of its own.

## Features

- [Render an icon](developer/rendering-icons.md): the template tag and the Python function, with attributes and defaults.
- [Choose how icons are drawn](developer/renderers.md): SVG files, icon fonts and sprite sheets, and several at once.
- [Use icon packs and aliases](developer/icon-packs-and-aliases.md): pull a ready-made set of names in by dotted path, and give one icon several names.
- [Use several renderers](developer/multiple-renderers.md): which renderer draws a name, and what happens when two define it.
- [Handle a missing icon](developer/missing-icons.md): an empty string in development, an error in production, and how to change that.
- [Write a renderer](developer/custom-renderers.md): draw icons in a way the built-in renderers do not.
- [Use it with django-mvp](developer/with-django-mvp.md): how django-mvp's `<c-icon>` reads your settings.

## Requirements

- Python 3.11 or later
- Django 5.2, 6.0 or 6.1

## Installation

```bash
pip install django-easy-icons
```

```python
# settings.py
INSTALLED_APPS = [
    ...,
    "easy_icons",
]

EASY_ICONS = {
    "default": {
        "renderer": "easy_icons.renderers.ProviderRenderer",
        "config": {"tag": "i"},
        "icons": {"home": "bi bi-house"},
    }
}
```

[Installation](developer/installation.md) explains each step.

## An example

```django
{% load easy_icons %}
{% icon "home" class="nav-icon" %}
```

With the settings above this writes `<i class="bi bi-house nav-icon"></i>`.

## Next steps

- [Developer guide](developer/index.md): one page for each feature.
- [Reference](reference/index.md): the settings, the template tag, the management command and the Python API.

## About the project

- [Decision records](adr/0001-renderer-strategy-architecture.md): why the renderer strategy, the single validation point, settings expansion and the registry are built as they are.
- [CHANGELOG.md](https://github.com/django-mvp/django-easy-icons/blob/main/CHANGELOG.md): what changed in each release.

## Support

Report a problem or ask a question in the [issue tracker](https://github.com/django-mvp/django-easy-icons/issues).

## Licence

MIT. See [LICENSE](https://github.com/django-mvp/django-easy-icons/blob/main/LICENSE).

```{toctree}
:hidden:
:caption: Developer guide
:maxdepth: 1

developer/index
developer/installation
developer/rendering-icons
developer/renderers
developer/icon-packs-and-aliases
developer/multiple-renderers
developer/missing-icons
developer/custom-renderers
developer/with-django-mvp
developer/usage-examples
```

```{toctree}
:hidden:
:caption: Reference
:maxdepth: 1

reference/index
reference/settings
reference/template-tag
reference/management-command
reference/renderers
api/index
```

```{toctree}
:hidden:
:caption: Decision records
:maxdepth: 1

adr/0001-renderer-strategy-architecture
adr/0002-single-validation-point
adr/0003-settings-star-expansion
adr/0004-registry-and-caching
```

```{toctree}
:hidden:
:caption: Contributing
:maxdepth: 1

contributing/standards/testing
contributing/standards/code-documentation
contributing/standards/django
```

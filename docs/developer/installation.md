# Installation

This page installs Django Easy Icons in a Django project, configures one renderer and renders an icon.

## Install the package

```bash
pip install django-easy-icons
```

The package needs Python 3.11 or later and Django 5.2, 6.0 or 6.1. It has no other dependencies.

## Add the app

```python
INSTALLED_APPS = [
    ...,
    "easy_icons",
]
```

The app has no models, so there is nothing to migrate. When Django starts, the app builds a registry of every icon name in your settings. See [Use several renderers](multiple-renderers.md).

## Configure a renderer

Describe where your icons come from in the `EASY_ICONS` setting. Each key names a renderer, and the one called `default` is the one used when nothing else says. This example maps two names to Bootstrap Icons' CSS classes:

```python
EASY_ICONS = {
    "default": {
        "renderer": "easy_icons.renderers.ProviderRenderer",
        "config": {"tag": "i"},
        "icons": {
            "home": "bi bi-house",
            "user": "bi bi-person",
        },
    }
}
```

`renderer` is the dotted path of a renderer class. `config` holds that renderer's options. `icons` maps the names you use in templates to what the renderer needs: CSS classes for `ProviderRenderer`, file names for `SvgRenderer`, symbol ids for `SpritesRenderer`. The package ships no icons, so the icon font, SVG files or sprite sheet are yours to load. The [settings reference](../reference/settings.md) describes every key.

## Render an icon

```django
{% load easy_icons %}
{% icon "home" %}
```

The page contains `<i class="bi bi-house"></i>`. If the page has nothing where the icon should be and `DEBUG` is on, the name is not in `EASY_ICONS`. See [Handle a missing icon](missing-icons.md).

## Render an icon from Python

```python
from easy_icons import icon

markup = icon("home", **{"class": "nav-icon"})
```

`icon` returns a string marked safe for templates.

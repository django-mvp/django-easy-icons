# Use several renderers

A project can use SVG files for its own icons and an icon font for the rest, by configuring one renderer for each in `EASY_ICONS`. The package then knows which renderer draws each name.

## Configure more than one renderer

```python
EASY_ICONS = {
    "default": {
        "renderer": "easy_icons.renderers.SvgRenderer",
        "config": {"svg_dir": "icons"},
        "icons": {"home": "home.svg"},
    },
    "fontawesome": {
        "renderer": "easy_icons.renderers.ProviderRenderer",
        "config": {"tag": "i"},
        "icons": {"heart": "fas fa-heart"},
    },
    "sprites": {
        "renderer": "easy_icons.renderers.SpritesRenderer",
        "config": {"sprite_url": "/static/icons.svg"},
        "icons": {"logo": "brand"},
    },
}
```

`{% icon "heart" %}` is drawn by `fontawesome` with no renderer named, because that renderer defines `heart`. Each renderer name is the key you chose.

## Force a renderer

Name it:

```django
{% icon "heart" renderer="fontawesome" %}
```

The name must be in that renderer's icons, or the icon is [missing](missing-icons.md).

## Know which renderer wins a shared name

When the app starts, it builds a registry from every renderer: `default` first, then the others in the order of the setting. The first renderer to define a name keeps it. Each later definition is logged as a warning on the `easy_icons` logger, naming the renderers and the one used. Keys in `EASY_ICONS` written in upper case are not renderers and are skipped.

With no renderer named, a name the registry does not have is missing. The renderer `default` is used for every name only when the registry is empty, as it is when `EASY_ICONS` has no renderer with icons.

## List the registry

```console
$ python manage.py show_icon_registry
```

prints each icon name beside its renderer, its value and a status: `OK`, or for a name defined twice `USED` and `SHADOWED`. `--show-collisions-only` prints just the names defined more than once, and `--format json` prints JSON. The [command reference](../reference/management-command.md) has the details.

The command reads the names written under each renderer's `icons`. It does not read packs, and it lists an aliased key as one entry. It ranks renderers in the order of the setting, so keep `default` first.

## Why the registry is built at startup

Settings do not change while the app runs, so the registry is built once and a lookup is one dictionary read with one answer. Renderer instances are cached the same way. The decision is recorded in [ADR 0004](../adr/0004-registry-and-caching.md).

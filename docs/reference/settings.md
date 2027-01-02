# Settings

## `EASY_ICONS`

A dictionary that describes where icons come from. Each key names a renderer, and each value is a dictionary. The renderer called `default` is read first by the registry and is the one used when the registry is empty. A key written in upper case is not a renderer and is skipped when the registry is built.

| Key | Type | Required | What it is |
|---|---|---|---|
| `renderer` | string | Yes | Dotted path of the renderer class, such as `easy_icons.renderers.SvgRenderer`. |
| `config` | dict | No | Keyword arguments passed to the renderer's `__init__`. It holds the renderer's own options and `default_attrs`. |
| `icons` | dict | No | Logical icon names mapped to renderer identifiers. A key with commas names several aliases. |
| `packs` | list of strings | No | Dotted paths of dictionaries of icons, merged in list order and under `icons`. |

`default_attrs`, in `config`, is a dictionary of HTML attributes written on every icon the renderer draws. An attribute passed when the icon is rendered replaces the default of the same name.

A setting that is not a dictionary, a renderer without a `renderer` path, and a renderer class that cannot be imported or built raise `ImproperlyConfigured` when the renderer is first used.

```python
EASY_ICONS = {
    "default": {
        "renderer": "easy_icons.renderers.ProviderRenderer",
        "config": {"tag": "i", "default_attrs": {"aria-hidden": "true"}},
        "packs": ["mypackage.icons.BOOTSTRAP"],
        "icons": {"home": "bi bi-house", "plus,add": "bi bi-plus"},
    },
}
```

## `EASY_ICONS_FAIL_SILENTLY`

| | |
|---|---|
| Type | boolean |
| Default | `settings.DEBUG` |

`True` renders a missing icon as an empty string. `False` raises `IconNotFoundError`. See [Handle a missing icon](../developer/missing-icons.md).

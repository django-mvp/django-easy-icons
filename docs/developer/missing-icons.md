# Handle a missing icon

An icon is missing when no renderer defines its name, or the renderer you named does not. What happens depends on `EASY_ICONS_FAIL_SILENTLY`.

## Decide what a missing icon does

```python
EASY_ICONS_FAIL_SILENTLY = False
```

| Value | A missing icon |
|---|---|
| `True` | Renders as an empty string. The page loads without it. |
| `False` | Raises `IconNotFoundError`. The message names the icon and lists up to ten available names. |

The setting defaults to the value of `DEBUG`, so a missing icon is an empty string in development and an error in production. Set it explicitly to get one behaviour in both.

## Fix an icon that renders nothing

1. Run `python manage.py show_icon_registry` and look for the name.
2. If it is absent, add it under `icons`, or check the pack that should define it: a pack that failed to import is logged as a warning.
3. If it is there under a renderer you did not expect, see [Use several renderers](multiple-renderers.md).

## Errors that are never silent

`FAIL_SILENTLY` covers only a missing name. A mistake in the configuration raises `ImproperlyConfigured` with a message naming it: `EASY_ICONS` is not a dictionary, a renderer has no `renderer` class path, a class cannot be imported, or it cannot be built (`SpritesRenderer` without a `sprite_url`, for instance). An SVG file with no `<svg>` tag raises `InvalidSvgError` when attributes are added to it.

## Why the default follows DEBUG

A missing icon is almost never worth a broken page during development, and is worth noticing before release. The package leaves the choice to you once you set the value.

# Built-in renderers

Each renderer is a class in `easy_icons.renderers`, named in the `renderer` key of an `EASY_ICONS` entry. All of them take `icons` and `default_attrs` from the settings through `BaseRenderer`, and pass attributes to `build_attrs`, which escapes every value. The [renderers guide](../developer/renderers.md) shows each in use.

| Renderer | Option | Default | What it does |
|---|---|---|---|
| `SvgRenderer` | `svg_dir` | `"icons"` | The template directory that holds the SVG files. |
| `ProviderRenderer` | `tag` | `"i"` | The element to write. |
| `SpritesRenderer` | `sprite_url` | required | The URL of the sprite sheet. Without it, `ValueError` is raised, which becomes `ImproperlyConfigured`. |

## `SvgRenderer`

The identifier is a file name under `svg_dir`, loaded as a Django template with `render_to_string`. The attributes, with `default_attrs`, are written on the first `<svg` of the file. With no attributes the file is returned unchanged. With attributes and no `<svg` in the file it raises `InvalidSvgError`.

## `ProviderRenderer`

Writes `<tag class="identifier extra-classes" attributes></tag>`. The identifier is a string of CSS classes, and a `class` attribute passed when rendering is added after them. A `class` in `default_attrs` is written as a separate, second `class` attribute.

## `SpritesRenderer`

Writes `<svg attributes><use href="sprite_url#identifier"></use></svg>`. The identifier is the symbol's id in the sprite sheet.

## Exceptions

| Exception | Raised when |
|---|---|
| `IconNotFoundError` | A name is not in a renderer's icons, or in the registry, and `EASY_ICONS_FAIL_SILENTLY` is false. |
| `InvalidSvgError` | A file rendered by `SvgRenderer` has no `<svg` tag and attributes have to be added. |

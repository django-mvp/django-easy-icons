# Management command

## `show_icon_registry`

`python manage.py show_icon_registry [--format {table,json}] [--show-collisions-only]`

Shows the icon names written under each renderer's `icons`, which renderer owns each, and the names defined by more than one renderer. It does not read `packs`, and a key with commas is one entry. It ranks renderers in the order of `EASY_ICONS`.

| Option | Default | Effect |
|---|---|---|
| `--format` | `table` | `table` prints a text table. `json` prints a JSON document. |
| `--show-collisions-only` | off | Print only the names defined by more than one renderer. |

## Table output

It starts with the effective `EASY_ICONS_FAIL_SILENTLY`, the number of unique icons and the number of collisions, then one row for each name and renderer: the name, the renderer, the value (cut at 30 characters) and a status. The status is `OK` for a name defined once, and `USED` or `SHADOWED` for one defined more than once. A collision summary follows.

## JSON output

| Key | Holds |
|---|---|
| `settings` | `{"fail_silently": …}`. |
| `registry` | Each name mapped to a list of `{"renderer", "value", "used"}`, `used` true for the first. |
| `collisions` | The names defined more than once. |

With `--show-collisions-only`, the document has only `collisions`, each name mapped to the same list of objects.

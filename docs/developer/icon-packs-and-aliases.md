# Use icon packs and aliases

An icon pack is a dictionary of icon names that lives in importable Python, so a package or a shared module can ship a set of names and projects pull it in by dotted path instead of copying a long `icons` block. An alias gives one icon several names.

## Use an icon pack

1. Find the dotted path of a pack, such as `mypackage.icons.BOOTSTRAP`. A pack is a module-level `dict` mapping logical names to renderer identifiers:

   ```python
   # mypackage/icons.py
   BOOTSTRAP = {
       "home": "bi bi-house",
       "user": "bi bi-person",
   }
   ```

2. List it under `packs` in a renderer:

   ```python
   EASY_ICONS = {
       "default": {
           "renderer": "easy_icons.renderers.ProviderRenderer",
           "config": {"tag": "i"},
           "packs": ["mypackage.icons.BOOTSTRAP"],
       }
   }
   ```

Every name in the pack now renders with that renderer.

## Override or add to a pack

Write the name under `icons` in the same renderer:

```python
"packs": ["mypackage.icons.BOOTSTRAP"],
"icons": {
    "home": "bi bi-house-fill",   # replaces the pack's entry
    "star": "bi bi-star",         # a name the pack does not have
},
```

Packs are merged in list order, so a later pack replaces an earlier one for any name they share. The renderer's own `icons` are merged last and replace the packs. This is decided for each name, so replacing one entry keeps the rest of the pack.

## Give an icon several names

Join the names with commas in one key, in `icons` or in a pack:

```python
"icons": {"plus,create,add": "bi bi-plus"},
```

`{% icon "plus" %}`, `{% icon "create" %}` and `{% icon "add" %}` all draw `bi bi-plus`. Spaces around a name are ignored. Because the comma separates names, a name cannot itself contain one. Within one key, a repeated name takes the last value.

## What happens to a pack that fails

A pack that cannot be imported, or that is not a dictionary, is logged as a warning on the `easy_icons` logger and skipped. Startup continues, and the icons in other packs and in `icons` still work. Check the log if a pack's names render nothing.

## Why a pack is a dictionary

A pack is data, with no registration step, so any package can publish one without depending on this one. A broken optional pack costs its own names and nothing else.

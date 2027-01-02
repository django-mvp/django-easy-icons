# Write a renderer

A renderer is a class that turns an icon name into markup. Write one when the built-in SVG, icon font and sprite renderers do not draw your icons, for example to write a custom element.

## Write and use a renderer

1. Subclass `easy_icons.base.BaseRenderer` and implement `render`:

   ```python
   from django.utils.safestring import SafeString
   from easy_icons.base import BaseRenderer


   class CustomElementRenderer(BaseRenderer):
       def render(self, name: str, **kwargs) -> SafeString:
           identifier = self.get_icon(name)
           attrs = self.build_attrs(**kwargs)
           return self.safe_return(f"<custom-icon {attrs}>{identifier}</custom-icon>")
   ```

2. Point a renderer in `EASY_ICONS` at it:

   ```python
   EASY_ICONS = {
       "default": {
           "renderer": "myproject.icons.CustomElementRenderer",
           "icons": {"home": "house"},
       }
   }
   ```

`{% icon "home" %}` now writes `<custom-icon>house</custom-icon>`.

## What the base class gives you

| Member | What it does |
|---|---|
| `self.icons` | The name-to-identifier mapping built from `packs` and `icons`. |
| `self.default_attrs` | A copy of `default_attrs` from `config`. |
| `get_icon(name)` | The identifier for a name. Raises `IconNotFoundError` for an unknown one. |
| `build_attrs(use_defaults=True, **kwargs)` | The attributes as an HTML string, with `kwargs` over the defaults. Every value is escaped. |
| `safe_return(content)` | Marks markup safe. Use it only on markup you built from escaped parts. |

## Take options from settings

Every key of `config` is passed to your `__init__` as a keyword argument, along with `icons`. Declare your options as keyword-only arguments and pass the rest on:

```python
class CustomElementRenderer(BaseRenderer):
    def __init__(self, *, element: str = "custom-icon", **kwargs):
        super().__init__(**kwargs)
        self.element = element
```

```python
"config": {"element": "my-icon", "default_attrs": {"aria-hidden": "true"}}
```

A renderer that cannot be built, such as one that raises in `__init__`, raises `ImproperlyConfigured` naming it. The base class ignores keyword arguments it does not know, so an option you misspell in `config` is dropped without an error.

## Why the settings are expanded into arguments

A renderer's options are ordinary keyword arguments, so its signature is its documentation and a type checker can read it. The decision is recorded in [ADR 0003](../adr/0003-settings-star-expansion.md).

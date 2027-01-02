# Use it with django-mvp

[django-mvp](https://github.com/django-mvp/django-mvp) uses Django Easy Icons to draw every icon in its components, so the settings you write here decide which icons a django-mvp project shows.

## How django-mvp draws an icon

django-mvp's `<c-icon name="search" />` component renders `{% icon name defaults=attrs.dict %}` with no renderer named, so the registry picks the renderer and every attribute the caller wrote is passed through. daisy-cotton's components that take an `icon` attribute write `<c-icon name="…" />` inside, so with django-mvp installed they use the same settings.

## Configure the icons django-mvp needs

Put your own icons and the package's icon names in the `default` renderer:

```python
EASY_ICONS = {
    "default": {
        "renderer": "easy_icons.renderers.ProviderRenderer",
        "config": {"tag": "i"},
        "packs": ["mvp.utils.BS5_ICONS"],
        "icons": {"dashboard": "bi bi-speedometer2"},
    },
}
```

`mvp.utils.BS5_ICONS` is the pack of Bootstrap Icons names django-mvp's own components use. List `"easy_icons"` in `INSTALLED_APPS`.

Keep everything in `default`. django-mvp's components ask for names without a renderer, and `default` is the renderer the registry reads first. django-mvp's [icons guide](https://github.com/django-mvp/django-mvp/blob/main/docs/icons.md) lists the names it uses.

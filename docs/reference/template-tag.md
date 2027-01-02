# Template tag

Load the library with `{% load easy_icons %}`.

## `icon`

`{% icon name renderer=None defaults=None **attributes %}`

| Argument | Type | Default | What it does |
|---|---|---|---|
| `name` | string | required | The logical icon name. |
| `renderer` | string | the renderer that registered `name` | The key of a renderer in `EASY_ICONS`. |
| `defaults` | dict | none | Attributes to apply. Attributes written on the tag override them. The tag updates this dictionary in place, and the key `name` is dropped from the result. |
| `use_defaults` | boolean | `True` | `False` leaves out the renderer's `default_attrs` for this icon. |
| any other keyword | any | none | An HTML attribute on the icon. A value is escaped. |

It returns the icon's markup marked safe, or an empty string when the icon is missing and `EASY_ICONS_FAIL_SILENTLY` is true. It raises `IconNotFoundError` when the icon is missing and the setting is false.

```django
{% icon "home" %}
{% icon "heart" renderer="fontawesome" class="gold" %}
{% icon "home" class="bg-primary" defaults=attr_dict %}
{% icon "home" use_defaults=False class="only-this-class" %}
```

The Python equivalent is `easy_icons.icon(name, renderer=None, **attributes)`.

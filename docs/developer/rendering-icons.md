# Render an icon

An icon is rendered by name, from a template with the `icon` tag or from Python with the `icon` function. Both take the same arguments and return the same markup.

## Render an icon in a template

1. Load the library at the top of the template: `{% load easy_icons %}`.
2. Write the tag with the icon's name: `{% icon "home" %}`.

The name is looked up in the [registry](multiple-renderers.md), which says which renderer draws it. To pick a renderer yourself, name it: `{% icon "heart" renderer="fontawesome" %}`.

## Render an icon in Python

```python
from easy_icons import icon

icon("home")
icon("heart", renderer="fontawesome", height="1em")
```

Use it where markup is built in code, such as a view or a form label. Pass attributes named `class` through a dictionary, since `class` is a Python keyword: `icon("home", **{"class": "nav-icon"})`.

## Add attributes to one icon

Every keyword you give the tag or function becomes an HTML attribute on the icon:

```django
{% icon "home" class="nav-icon" title="Go home" height="2em" %}
```

Where the attributes land depends on the renderer: on the `<svg>` element for `SvgRenderer` and `SpritesRenderer`, and on the icon's element for `ProviderRenderer`. With `ProviderRenderer`, `class` is written after the icon's own classes.

## Give every icon the same attributes

Put attributes in a renderer's `default_attrs` and every icon it draws carries them:

```python
"config": {
    "default_attrs": {"aria-hidden": "true", "height": "1em", "fill": "currentColor"},
}
```

An attribute you pass on one icon replaces the default of the same name. It does not merge with it: `class="large"` replaces a default `class="icon"` on an SVG icon.

With `ProviderRenderer`, a `class` in `default_attrs` is written as a second `class` attribute, beside the one that carries the icon's classes, and browsers use only the first. Put shared classes in the icon's own mapping instead, or pass `class` on each icon.

## Draw one icon without the defaults

Pass `use_defaults=False`:

```django
{% icon "home" use_defaults=False class="only-this-class" %}
```

```python
icon("home", use_defaults=False, **{"class": "only-this-class"})
```

## Pass a dictionary of attributes

In a template, `defaults` takes a dictionary of attributes. Attributes written on the tag override the ones in it:

```django
{% icon "home" class="bg-primary" defaults=attr_dict %}
```

The tag updates the dictionary you pass in place, so pass a copy if the same dictionary is used again. The key `name` in it is dropped. django-mvp's `<c-icon>` passes the attributes a caller wrote this way.

## Why the attributes are yours

The tag adds nothing beyond what you give it and what `default_attrs` says. Icon sizing, colour and accessibility attributes such as `aria-hidden` or `role` are your choice, set once in `default_attrs` or per icon.

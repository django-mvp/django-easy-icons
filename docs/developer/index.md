# Developer guide

This guide is for a developer adding icons to a Django project with Django Easy Icons. Each page covers one feature: what it does, the tasks you do with it, and why it works the way it does.

- [Installation](installation.md): install the package, configure a renderer and render your first icon.
- [Render an icon](rendering-icons.md): the template tag, the Python function, attributes and default attributes.
- [Renderers](renderers.md): SVG files, icon fonts and sprite sheets in detail.
- [Use icon packs and aliases](icon-packs-and-aliases.md): share a set of names, and give one icon several.
- [Use several renderers](multiple-renderers.md): which renderer draws a name, and how to inspect the registry.
- [Handle a missing icon](missing-icons.md): what happens when a name matches nothing.
- [Write a renderer](custom-renderers.md): draw icons in a way the built-in renderers do not.
- [Use it with django-mvp](with-django-mvp.md): how django-mvp's `<c-icon>` uses your settings.
- [Usage examples](usage-examples.md): icons in navigation, forms, tables and dialogs.

The [reference](../reference/index.md) lists every setting, the tag, the command and the classes.

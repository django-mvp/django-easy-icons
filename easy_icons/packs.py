"""Starter icon packs: common actions and objects, named alike in two icon sets.

Each pack maps the same names to the classes of one icon font, for
``easy_icons.renderers.ProviderRenderer`` with ``{"tag": "i"}``. List one under
``packs`` and override any entry under ``icons``::

    EASY_ICONS = {
        "default": {
            "renderer": "easy_icons.renderers.ProviderRenderer",
            "config": {"tag": "i"},
            "packs": ["easy_icons.packs.BOOTSTRAP_ICONS"],
            "icons": {"home": "bi bi-house-fill"},
        }
    }

The project loads the icon font's stylesheet itself: Bootstrap Icons 1.11 or later
for ``BOOTSTRAP_ICONS``, and Font Awesome 6 Free or later for ``FONT_AWESOME``.
Every name in ``FONT_AWESOME`` uses a free solid icon.
"""

BOOTSTRAP_ICONS = {
    "add,create,new,plus": "bi bi-plus-lg",
    "edit,update,pencil": "bi bi-pencil",
    "delete,remove,trash": "bi bi-trash",
    "save": "bi bi-floppy",
    "cancel,close": "bi bi-x-lg",
    "confirm,check,done": "bi bi-check-lg",
    "search": "bi bi-search",
    "filter": "bi bi-funnel",
    "sort": "bi bi-arrow-down-up",
    "view,show,preview": "bi bi-eye",
    "hide": "bi bi-eye-slash",
    "download": "bi bi-download",
    "upload": "bi bi-upload",
    "export": "bi bi-box-arrow-up",
    "import": "bi bi-box-arrow-in-down",
    "print": "bi bi-printer",
    "share": "bi bi-share",
    "copy,duplicate": "bi bi-copy",
    "link": "bi bi-link-45deg",
    "refresh,reload": "bi bi-arrow-clockwise",
    "undo": "bi bi-arrow-counterclockwise",
    "back,previous": "bi bi-arrow-left",
    "forward,next": "bi bi-arrow-right",
    "menu": "bi bi-list",
    "more,options": "bi bi-three-dots",
    "settings,configure": "bi bi-gear",
    "home": "bi bi-house",
    "user,profile,account": "bi bi-person",
    "users,people,team": "bi bi-people",
    "login,sign-in": "bi bi-box-arrow-in-right",
    "logout,sign-out": "bi bi-box-arrow-right",
    "email,mail": "bi bi-envelope",
    "notifications,bell": "bi bi-bell",
    "calendar,date": "bi bi-calendar",
    "help,question": "bi bi-question-circle",
    "info": "bi bi-info-circle",
    "warning": "bi bi-exclamation-triangle",
    "lock": "bi bi-lock",
    "unlock": "bi bi-unlock",
    "favorite,star": "bi bi-star",
}

FONT_AWESOME = {
    "add,create,new,plus": "fa-solid fa-plus",
    "edit,update,pencil": "fa-solid fa-pen",
    "delete,remove,trash": "fa-solid fa-trash",
    "save": "fa-solid fa-floppy-disk",
    "cancel,close": "fa-solid fa-xmark",
    "confirm,check,done": "fa-solid fa-check",
    "search": "fa-solid fa-magnifying-glass",
    "filter": "fa-solid fa-filter",
    "sort": "fa-solid fa-sort",
    "view,show,preview": "fa-solid fa-eye",
    "hide": "fa-solid fa-eye-slash",
    "download": "fa-solid fa-download",
    "upload": "fa-solid fa-upload",
    "export": "fa-solid fa-file-export",
    "import": "fa-solid fa-file-import",
    "print": "fa-solid fa-print",
    "share": "fa-solid fa-share-nodes",
    "copy,duplicate": "fa-solid fa-copy",
    "link": "fa-solid fa-link",
    "refresh,reload": "fa-solid fa-rotate-right",
    "undo": "fa-solid fa-rotate-left",
    "back,previous": "fa-solid fa-arrow-left",
    "forward,next": "fa-solid fa-arrow-right",
    "menu": "fa-solid fa-bars",
    "more,options": "fa-solid fa-ellipsis",
    "settings,configure": "fa-solid fa-gear",
    "home": "fa-solid fa-house",
    "user,profile,account": "fa-solid fa-user",
    "users,people,team": "fa-solid fa-users",
    "login,sign-in": "fa-solid fa-right-to-bracket",
    "logout,sign-out": "fa-solid fa-right-from-bracket",
    "email,mail": "fa-solid fa-envelope",
    "notifications,bell": "fa-solid fa-bell",
    "calendar,date": "fa-solid fa-calendar",
    "help,question": "fa-solid fa-circle-question",
    "info": "fa-solid fa-circle-info",
    "warning": "fa-solid fa-triangle-exclamation",
    "lock": "fa-solid fa-lock",
    "unlock": "fa-solid fa-unlock",
    "favorite,star": "fa-solid fa-star",
}

__all__ = ["BOOTSTRAP_ICONS", "FONT_AWESOME"]

"""The starter icon packs: the same names in both, and usable as any pack is."""

import pytest
from django.test import override_settings

from easy_icons import icon, packs
from easy_icons.utils import clear_cache, load_and_merge_packs

PACKS = {
    "easy_icons.packs.BOOTSTRAP_ICONS": "bi bi-",
    "easy_icons.packs.FONT_AWESOME": "fa-solid fa-",
}


@pytest.fixture(autouse=True)
def fresh_cache():
    clear_cache()
    yield
    clear_cache()


def config(pack, icons=None):
    return {
        "default": {
            "renderer": "easy_icons.renderers.ProviderRenderer",
            "config": {"tag": "i"},
            "packs": [pack],
            "icons": icons or {},
        }
    }


class TestStarterPacks:
    """What the two packs hold."""

    def test_both_packs_name_the_same_icons_in_the_same_order(self):
        assert list(packs.BOOTSTRAP_ICONS) == list(packs.FONT_AWESOME)

    @pytest.mark.parametrize(("path", "prefix"), PACKS.items())
    def test_every_entry_is_a_class_of_its_icon_font(self, path, prefix):
        loaded = load_and_merge_packs([path], "default")

        assert loaded
        assert all(value.startswith(prefix) for value in loaded.values())

    @pytest.mark.parametrize("path", PACKS)
    def test_the_aliases_of_an_entry_draw_the_same_icon(self, path):
        loaded = load_and_merge_packs([path], "default")

        assert loaded["add"] == loaded["create"] == loaded["new"] == loaded["plus"]
        assert loaded["delete"] == loaded["remove"] == loaded["trash"]
        assert loaded["login"] == loaded["sign-in"]

    def test_no_name_is_given_to_two_icons(self):
        names = [
            name.strip() for key in packs.BOOTSTRAP_ICONS for name in key.split(",")
        ]

        assert len(names) == len(set(names))


class TestStarterPacksInSettings:
    """A starter pack listed in EASY_ICONS, as a project uses it."""

    def test_a_pack_listed_in_settings_renders_its_icons(self):
        with override_settings(EASY_ICONS=config("easy_icons.packs.BOOTSTRAP_ICONS")):
            assert 'class="bi bi-pencil"' in icon("edit")

    def test_an_entry_under_icons_replaces_the_packs_and_keeps_the_rest(self):
        overrides = {"home": "fa-solid fa-house-chimney"}
        with override_settings(
            EASY_ICONS=config("easy_icons.packs.FONT_AWESOME", overrides)
        ):
            assert 'class="fa-solid fa-house-chimney"' in icon("home")
            assert 'class="fa-solid fa-magnifying-glass"' in icon("search")

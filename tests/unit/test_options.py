import pytest
from django.core.checks import run_checks
from django.template import Context
from django.test import RequestFactory

from allauth_oat import conf
from allauth_oat.templatetags import allauth_oat as tags


@pytest.fixture
def options(db, settings):
    def change(**values):
        settings.ALLAUTH_OAT = values

    change()
    return change


def test_defaults(options, db):
    theme = tags.theme(Context({"request": RequestFactory().get("/")}))
    assert theme["site_name"] == "example.com"
    assert theme["home_url"] == "/"
    assert theme["scheme"] == ""
    assert theme["logo"] == ""
    assert len(theme["stylesheets"]) == 1


def test_a_page_without_a_request_has_no_name(options):
    assert tags.theme(Context())["site_name"] == ""


def test_own_values(options):
    options(
        SITE_NAME="Shop",
        LOGO="shop/logo.svg",
        HOME_URL="/start/",
        COLOR_SCHEME="dark",
        STYLESHEETS=["shop/login.css", "https://example.com/a.css"],
    )
    theme = tags.theme(Context())
    assert theme["site_name"] == "Shop"
    assert theme["logo"] == "/static/shop/logo.svg"
    assert theme["home_url"] == "/start/"
    assert theme["scheme"] == "dark"
    assert theme["stylesheets"][1:] == ["/static/shop/login.css", "https://example.com/a.css"]


def test_the_name_can_be_left_out(options):
    options(SITE_NAME="")
    assert tags.theme(Context({"request": RequestFactory().get("/")}))["site_name"] == ""


def messages() -> list[str]:
    """What `manage.py check` says about the theme."""
    return [message.id for message in run_checks() if message.id.startswith("allauth_oat.")]


def test_checks_accept_the_defaults(options):
    options(**conf.DEFAULTS)
    assert messages() == []


@pytest.mark.parametrize(
    ("values", "expected"),
    [
        ({"SITENAME": "Shop"}, "allauth_oat.W001"),
        ({"COLOR_SCHEME": "black"}, "allauth_oat.E002"),
        ({"STYLESHEETS": "shop/login.css"}, "allauth_oat.E003"),
    ],
)
def test_checks_find_mistakes(options, values, expected):
    options(**values)
    assert messages() == [expected]


def test_checks_find_the_wrong_order(options, settings):
    others = [name for name in settings.INSTALLED_APPS if name != "allauth_oat"]
    settings.INSTALLED_APPS = [*others, "allauth_oat"]
    assert messages() == ["allauth_oat.E001"]

from django.apps import AppConfig


class AllauthOatConfig(AppConfig):
    name = "allauth_oat"
    verbose_name = "allauth in Oat UI"

    def ready(self) -> None:
        from . import checks  # noqa: F401

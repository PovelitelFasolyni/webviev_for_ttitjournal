import flet as ft
from flet_webview import WebView


def ttit(page: ft.Page):
    # 1. Убираем внутренние у саммой страницы flet
    page.padding = 0
    page.spacing = 0
    # Пробуем сделать фон страницы flet прозрачным
    page.bgcolor = ft.Colors.TRANSPARENT

    # 2. Добавляем SafeArea и WebViev
    page.add(
        ft.SafeArea(
            expand=True,
            # Убираем отступы внутри SafeArea, чтобы контент прилегал к краям
            content=WebView(
                url="https://ttit-journal.duckdns.org/",
                expand=True
            )
        )
    )


ft.run(ttit)

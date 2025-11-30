import flet as ft
from user_controls.nav_buttons import NavButtons


def StartView(page: ft.Page):
    return ft.View(
        route="/",
        controls=[NavButtons(page)],
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        vertical_alignment=ft.MainAxisAlignment.CENTER
    )
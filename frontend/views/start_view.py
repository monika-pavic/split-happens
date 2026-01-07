import flet as ft
from user_controls.nav_buttons import NavButtons, TestButton
from ui_assets.text_assets import ShowLogo


def StartView(page: ft.Page):
    return ft.View(
        route="/start",
        bgcolor="#EAFFFD",
        controls=[
                ShowLogo(),
                NavButtons(page),
                TestButton()
                ],
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        vertical_alignment=ft.MainAxisAlignment.CENTER
    )
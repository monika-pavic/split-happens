import flet as ft
from user_controls.nav_buttons import NavButtons, TestButton, TestButton1, TestButton2, TestButton3
from ui_components.logo import ShowLogo


def StartView(page: ft.Page):
    return ft.View(
        route="/start",
        bgcolor="#EAFFFD",
        controls=[
                ShowLogo(width=200, height=200),
                NavButtons(page),
                TestButton(page),
                TestButton1(page),
                TestButton2(page),
                TestButton3(page)
                ],
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        vertical_alignment=ft.MainAxisAlignment.CENTER
    )
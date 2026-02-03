import flet as ft
from user_controls.nav_buttons import NavButtons
from ui_components.logo import ShowLogo
from controller.authentification_service import check_current_token


def StartView(page: ft.Page):
    if check_current_token(page):
        page.go("/home")
    else:
        return ft.View(
            route="/start",
            bgcolor="#EAFFFD",
            controls=[
                    ShowLogo(width=200, height=200),
                    NavButtons(page),
                    # TestButton(page),
                    # TestButton2(page),
                    # TestButton3(page),
                    # settleUpWho(page)'
                    ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            vertical_alignment=ft.MainAxisAlignment.CENTER
    )
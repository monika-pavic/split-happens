import flet as ft
from user_controls.nav_buttons import BackButtons

def RegisterView(page: ft.Page):

    return ft.View(
        route="/register",
        controls=[
            ft.Text("This is the register page."),
            BackButtons(page)
        ], 
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        vertical_alignment=ft.MainAxisAlignment.CENTER
    )
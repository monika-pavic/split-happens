import flet as ft
from user_controls.nav_buttons import BackButtons

def LoginView(page: ft.Page):

    return ft.View(
        route="/login",
        controls=[
            ft.Text("This is the login page."),
            BackButtons(page)
        ], 
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        vertical_alignment=ft.MainAxisAlignment.CENTER
    )

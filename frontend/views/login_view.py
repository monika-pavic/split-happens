import flet as ft

def LoginView(page: ft.Page):

    return ft.View(
        route="/login",
        controls=[
            ft.Text("This is the login page.")
        ], 
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        vertical_alignment=ft.MainAxisAlignment.CENTER
    )

import flet as ft

def RegisterView(page: ft.Page):

    return ft.View(
        route="/register",
        controls=[
            ft.Text("This is the register page.")
        ], 
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        vertical_alignment=ft.MainAxisAlignment.CENTER
    )
    


import flet as ft

def NavButtons(page: ft.Page):

    def go_login(e):
        page.go("/login")

    def go_register(e):
        page.go("/register")

    appName = ft.Text("Split-Happens",size=20)
    slogan = ft.Text("Split the bill, keep the squad.")
    login = ft.FilledButton(text="Login", on_click=go_login)
    register = ft.FilledButton(text="Register", on_click=go_register)

    return ft.Column(
        controls=[appName, slogan, login, register],
        alignment=ft.MainAxisAlignment.CENTER,
        horizontal_alignment=ft.CrossAxisAlignment.CENTER
    )
      
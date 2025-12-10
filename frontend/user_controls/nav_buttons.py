import flet as ft


def NavButtons(page: ft.Page):

    def go_login(e):
        page.go("/login")

    def go_register(e):
        page.go("/register")

    appName = ft.Text("SPLIT HAPPENS",size=25,  weight=ft.FontWeight.BOLD, color="#004647")
    slogan = ft.Text("Split the bill, keep the squad.", color="#004647")
    login = ft.FilledButton(text="Login", on_click=go_login, bgcolor="#DE7A22")
    register = ft.FilledButton(text="Register", on_click=go_register, bgcolor= "#F4CC70")

    return ft.Column(
        controls=[appName, slogan, login, register],
        alignment=ft.MainAxisAlignment.CENTER,
        horizontal_alignment=ft.CrossAxisAlignment.CENTER
    )

def BackButtons(page: ft.Page):
    
    def go_start(e):
        page.go("/start")

    return ft.Column(
        controls=[ft.FilledButton(text="Back", on_click=go_start, bgcolor="#3BBDB3")]
    )

# This section's purpose is to check if the background color is actually changed :)
def TestButton():

    def test_text():
        return ft.TextField(value="Hallo :)", color="#004647")

    return ft.Column(
        controls=[ft.FilledButton(text="TEST", on_click=test_text, bgcolor="#EAFFFD")]
    )

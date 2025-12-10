import flet as ft
from flet import View
from views.start_view import StartView
from views.login_view import LoginView
from views.register_view import RegisterView

def main(page: ft.Page):
    page.theme_mode = 'light'
    page.bgcolor = "#EAFFFD"
    

    def route_change(route):
        page.views.clear()

        if page.route == "/start":
            page.views.append(StartView(page))

        elif page.route == "/login":
            page.views.append(LoginView(page))
        
        elif page.route == "/register":
            page.views.append(RegisterView(page))

        page.update()

    page.on_route_change = route_change

    page.go("/start")

ft.app(target=main, assets_dir="assets")
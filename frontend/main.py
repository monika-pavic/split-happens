import flet as ft
from router import Router
from routes import ROUTES
from controller.user_service import get_all_users
from controller.categorie_service import get_categories


def main(page: ft.Page):
    page.theme_mode = "light"
    #page.bgcolor = "#EAFFFD"  define background color in every view , it will be painted over !!!

    page.session.set("username", "Maya") # default values for presentation
    page.session.set("email", "admin1@gmail.com")
    page.session.set("groupname", "Brot Kolonie")

    Router(page, ROUTES)
    page.go("/start")
    #test_request()
    get_all_users()


ft.app(target=main, assets_dir="assets")

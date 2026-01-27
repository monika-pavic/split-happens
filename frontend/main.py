import flet as ft
from router import Router
from routes import ROUTES


def main(page: ft.Page):
    page.theme_mode = "light"
    #page.bgcolor = "#EAFFFD"  define background color in every view , it will be painted over !!!

    page.session.set("username", "Maya") # default values for presentation
    page.session.set("email", "admin1@gmail.com")
    page.session.set("groupname", "Example Group Name")

    Router(page, ROUTES)
    page.go("/start")

ft.app(target=main, assets_dir="assets")

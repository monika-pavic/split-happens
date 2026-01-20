import flet as ft
from ui_components.logo import ShowLogo


BG = "#E7FFFD"
DARK = "#004647"
TEXTFIELD = "#ECECEC"

def RegisterView(page: ft.Page):
    def go_login(e):
        page.go("/login")

    header = ft.Container(
        width=float("inf"),
        height=240,
        bgcolor=DARK,
        padding=ft.padding.only(left=40, right=40, top=28),
        border_radius=ft.border_radius.only(bottom_left=90, bottom_right=90),
        content=ft.Column(
            spacing=14,
            controls=[
                ft.Row(
                    spacing=12,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Container(width=56, height=56, content=ShowLogo(width=40, height=40)),
                        ft.Text("SPLIT HAPPENS", color="white", size=16, weight=ft.FontWeight.W_600),
                    ],
                ),
                ft.Row(
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    controls=[
                        ft.TextButton(
                            "LOGIN",
                            on_click=go_login,
                            style=ft.ButtonStyle(
                                color={"": "#9F9F9F"},
                                text_style=ft.TextStyle(size=14, weight=ft.FontWeight.W_600),
                                padding={"": ft.padding.symmetric(horizontal=6, vertical=2)},
                            ),
                        ),
                        ft.Text("SIGN UP", color="white", size=18, weight=ft.FontWeight.W_700),
                    ],
                ),
            ],
        ),
    )
    password_tf = ft.TextField(
        bgcolor=TEXTFIELD,
        border=ft.InputBorder.NONE,
        height=44,
        password=True,
        can_reveal_password=False, 
        content_padding=ft.padding.symmetric(horizontal=12, vertical=10),
        expand=True,
    )
    def toggle_password(e):
        password_tf.password = not password_tf.password
        e.control.text = "Hide" if not password_tf.password else "Show"
        page.update()

    show_btn = ft.TextButton(
        "Show",
        on_click=toggle_password,
        style=ft.ButtonStyle(
            padding={"": ft.padding.symmetric(horizontal=8, vertical=0)},
        ),
    )
    box = ft.Container(
        width=340,
        bgcolor="white",
        padding=18,
        border_radius=12,
        content=ft.Column(
            spacing=10,
            tight=True,
            controls=[
                ft.Text("Name", size=12, color="#000000"),
                ft.TextField(
                    bgcolor=TEXTFIELD,
                    border=ft.InputBorder.NONE,
                    height=44,
                    content_padding=ft.padding.symmetric(horizontal=12, vertical=10),
                ),
                ft.Text("Firstname", size=12, color="#000000"),
                ft.TextField(
                    bgcolor=TEXTFIELD,
                    border=ft.InputBorder.NONE,
                    height=44,
                    content_padding=ft.padding.symmetric(horizontal=12, vertical=10),
                ),
                ft.Text("Username", size=12, color="#000000"),
                ft.TextField(
                    bgcolor=TEXTFIELD,
                    border=ft.InputBorder.NONE,
                    height=44,
                    content_padding=ft.padding.symmetric(horizontal=12, vertical=10),
                ),
                ft.Text("Email Adress", size=12, color="#000000"),
                ft.TextField(
                    bgcolor=TEXTFIELD,
                    border=ft.InputBorder.NONE,
                    height=44,
                    content_padding=ft.padding.symmetric(horizontal=12, vertical=10),
                ),
                ft.Text("Password", size=12, color="#000000"),
                ft.Row(
                    spacing=8,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        password_tf,
                        show_btn,
                    ],
                ),
            ],
        ),
    )
    body = ft.Container(
        expand=True,
        bgcolor=BG,
        content=ft.Stack(
            expand=True,
            controls=[
                header,
                ft.Container(
                    margin=ft.margin.only(top=140),
                    content=ft.Row(
                        alignment=ft.MainAxisAlignment.CENTER,
                        controls=[box],
                    ),
                ),
            ],
        ),
    )
    return ft.View(
        route="/register",
        padding=0,
        controls=[body],
    )

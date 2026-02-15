import flet as ft
from ui_components.logo import ShowLogo
from controller.authentification_service import login
from core.exceptions import FailedToLoginException
from controller.authentification_service import refresh_token

BG = "#E7FFFD"
DARK = "#004647"
TEXTFIELD = "#ECECEC"
SEA = "#3BBDB3"


def LoginView(page: ft.Page):

    # ----------------------------
    # Navigation
    # ----------------------------

    if refresh_token(page):    # Auto Login via Refresh Token!
        page.go("/home")
    
    def go_register(e):
        page.go("/register")

    def go_home(e):
        page.go("/home")

    # ----------------------------
    # Authentication Service
    # ----------------------------

    def authenticate_user(email_tf, password_tf):
        try:
            login(page, email_tf.value, password_tf.value)
            go_home(None)
        except FailedToLoginException as e:
            banner = ft.Banner(
            leading=ft.Icon(ft.Icons.ERROR_OUTLINE, color=ft.Colors.PRIMARY),
            content=ft.Text(f"Login failed. {e}"),
            actions=[ft.TextButton("Dismiss", on_click=lambda _: page.close(banner))],
            bgcolor=ft.Colors.SECONDARY_CONTAINER,
            open=True,
            )
            page.open(banner)

    # ----------------------------
    # Header Layout
    # ----------------------------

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
                        ft.Text("LOGIN", color="white", size=18, weight=ft.FontWeight.W_700),
                        ft.TextButton(
                            "SIGN UP",
                            on_click=go_register,
                            style=ft.ButtonStyle(
                                color={"": "#9F9F9F"},
                                text_style=ft.TextStyle(size=14, weight=ft.FontWeight.W_600),
                                padding={"": ft.padding.symmetric(horizontal=6, vertical=2)},
                            ),
                        ),
                    ],
                ),
            ],
        ),
    )

    # ----------------------------
    # Input fields (username & password)
    # ----------------------------

    email_tf = ft.TextField(
        bgcolor=TEXTFIELD,
        border=ft.InputBorder.NONE,
        height=44,
        content_padding=ft.padding.symmetric(horizontal=12, vertical=10),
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

    # ----------------------------
    # Show or hide password 
    # ----------------------------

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
                ft.Text("Email Address", size=12, color="#000000"),
                email_tf,
                ft.Text("Password", size=12, color="#000000"),
                ft.Row(
                    spacing=8,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[password_tf, show_btn],
                ),
            ],
        ),
    )

    # ----------------------------
    # Submit Button (Authentication Trigger)
    # ----------------------------

    done_button_bar = ft.Container(
        left=0,
        right=0,
        bottom=40,            
        height=90,           
        alignment=ft.alignment.center,
        content=ft.Container(
            height=48,
            width=220,
            bgcolor=SEA,
            border_radius=6,
            content=ft.TextButton(
                "Done",
                on_click=lambda e: authenticate_user(email_tf, password_tf),
                style=ft.ButtonStyle(
                    color={"": "white"},
                    text_style=ft.TextStyle(size=14, weight=ft.FontWeight.W_500),
                ),
            ),
        ),
    )

    # ----------------------------
    # Layout & View
    # ----------------------------
   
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
                done_button_bar,
            ],
        ),
    )

    return ft.View(
        route="/login",
        padding=0,
        controls=[body],
    )

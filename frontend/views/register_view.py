import flet as ft
from ui_components.logo import ShowLogo

from controller.authentification_service import register_user, login
from models.user_model import UserCreate

BG = "#E7FFFD"
DARK = "#004647"
TEXTFIELD = "#ECECEC"
SEA = "#3BBDB3"


def RegisterView(page: ft.Page):

    def snack(msg: str):
        page.snack_bar = ft.SnackBar(ft.Text(msg))
        page.snack_bar.open = True
        page.update()

    def go_login(e):
        page.go("/login")

    def go_home(e=None):
        page.go("/home")

    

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
                        ft.Container(
                            width=56,
                            height=56,
                            content=ShowLogo(width=40, height=40),
                        ),
                        ft.Text(
                            "SPLIT HAPPENS",
                            color="white",
                            size=16,
                            weight=ft.FontWeight.W_600,
                        ),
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
                                text_style=ft.TextStyle(
                                    size=14,
                                    weight=ft.FontWeight.W_600,
                                ),
                                padding={
                                    "": ft.padding.symmetric(
                                        horizontal=6, vertical=2
                                    )
                                },
                            ),
                        ),
                        ft.Text(
                            "SIGN UP",
                            color="white",
                            size=18,
                            weight=ft.FontWeight.W_700,
                        ),
                    ],
                ),
            ],
        ),
    )

    

    name_tf = ft.TextField(
        bgcolor=TEXTFIELD,
        border=ft.InputBorder.NONE,
        height=44,
        content_padding=ft.padding.symmetric(horizontal=12, vertical=10),
    )

    firstname_tf = ft.TextField(
        bgcolor=TEXTFIELD,
        border=ft.InputBorder.NONE,
        height=44,
        content_padding=ft.padding.symmetric(horizontal=12, vertical=10),
    )

    username_tf = ft.TextField(
        bgcolor=TEXTFIELD,
        border=ft.InputBorder.NONE,
        height=44,
        content_padding=ft.padding.symmetric(horizontal=12, vertical=10),
    )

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

   

    def on_done(e):
        print("[UI] Done clicked")

        # einfache Validierung
        if not firstname_tf.value or not name_tf.value:
            snack("Please enter name and firstname.")
            return

        if not username_tf.value:
            snack("Please enter username.")
            return

        if not email_tf.value or "@" not in email_tf.value:
            snack("Please enter a valid email.")
            return

        if not password_tf.value:
            snack("Please enter password.")
            return

        plain_password = password_tf.value

        user = UserCreate(
            username=username_tf.value.strip(),
            email=email_tf.value.strip(),
            password=plain_password,  # für Pydantic-Validation im Frontend
            firstname=firstname_tf.value.strip(),
            lastname=name_tf.value.strip(),
        )

        try:
            created = register_user(page, user, plain_password)
            snack(f"Account created: {created.email}")

            # Optional Auto-Login
            try:
                login(page, user.email, plain_password)
                go_home()
            except Exception:
                page.go("/login")

        except Exception as ex:
            snack(str(ex))

   

    box = ft.Container(
        width=340,
        bgcolor="white",
        padding=18,
        border_radius=12,
        content=ft.Column(
            spacing=10,
            tight=True,
            controls=[
                ft.Text("Name", size=12),
                name_tf,
                ft.Text("Firstname", size=12),
                firstname_tf,
                ft.Text("Username", size=12),
                username_tf,
                ft.Text("Email Address", size=12),
                email_tf,
                ft.Text("Password", size=12),
                ft.Row(
                    spacing=8,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[password_tf, show_btn],
                ),
            ],
        ),
    )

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
                on_click=on_done,
                style=ft.ButtonStyle(
                    color={"": "white"},
                    text_style=ft.TextStyle(
                        size=14,
                        weight=ft.FontWeight.W_500,
                    ),
                ),
            ),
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
                done_button_bar,
            ],
        ),
    )

    return ft.View(
        route="/register",
        padding=0,
        controls=[body],
    )

import flet as ft

DARK = "#004647"
SEA = "#3BBDB3"
BG = "#EAFFFD"

def HomeView(page: ft.Page):

    def go_profile(e):
        page.go("/profile")

    stats_box = ft.Container(
        bgcolor=BG,
        padding=20,
        border_radius=20,
        margin=ft.margin.symmetric(horizontal=40),
        content=ft.Row(
            alignment=ft.MainAxisAlignment.SPACE_AROUND,
            controls=[
                ft.Column(
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Text("You are owed", color=DARK, size=16),
                        ft.Text("1500€", color=DARK, size=24, weight="bold"), # get value from backend
                    ]
                ),
                ft.Column(
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Text("You owe", color=DARK, size=16),
                        ft.Text("750€", color=DARK, size=24, weight="bold"), # get value from backend
                    ]
                ),
            ]
        )
    )

    header = ft.Container(
        padding=ft.padding.only(top=40),
        alignment=ft.alignment.top_center,
        content=ft.Column(
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=15,
            controls=[
                ft.Text(
                    "SPLIT HAPPENS",
                    color="white",
                    size=28,
                    weight=ft.FontWeight.W_500,
                ),
                ft.IconButton(
                    icon=ft.Icons.ACCOUNT_CIRCLE,
                    icon_size=90,
                    bgcolor="white",
                    on_click=go_profile,
                    tooltip="Profile",
                    style=ft.ButtonStyle(color={"": DARK}),
                ),
                ft.Text(
                    "Username", # get username from backend!!
                    color="white",
                    size=20,
                    weight=ft.FontWeight.W_400,
                ),
                stats_box,
            ],
        ),
    )

    body = ft.Container(
        expand=True,
        bgcolor=SEA,
        content=header
    )

    footer = ft.Container(
        height=300,
        bgcolor=BG,
        border_radius=ft.border_radius.only(
            top_left=80,
            top_right=80,
        ),
        alignment=ft.alignment.center,
    )

    layout = ft.Stack(
        expand=True,
        controls=[
            body,  # ebene 0
            ft.Container(
                alignment=ft.alignment.bottom_center,
                content=footer,
            ),
            header, # oberste ebene
        ],
    )

    return ft.View(
        route="/home",
        padding=0,
        controls=[layout],
    )

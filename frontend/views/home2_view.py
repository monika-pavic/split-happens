import flet as ft

DARK = "#004647"
SEA = "#3BBDB3"
BG = "#EAFFFD"

# ------------------
# This view ist not connected and therefore unreachable
# Displaying Individual Expenses = OPTIONAL FEATURE!
# ------------------

def Home2View(page: ft.Page):

    def go_profile(e):
        page.go("/profile")

    def go_home(e):
        page.go("/home")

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
                        ft.Text("300€", color=DARK, size=24, weight="bold"),
                    ]
                ),
                ft.Column(
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Text("You owe", color=DARK, size=16),
                        ft.Text("500€", color=DARK, size=24, weight="bold"),
                    ]
                ),
            ]
        )
    )

    header = ft.Container(
        bgcolor=SEA,
        padding=ft.padding.only(top=40, bottom=25),
        alignment=ft.alignment.top_center,
        border_radius=ft.border_radius.only(   
            bottom_left=80,
            bottom_right=80,
        ),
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
                    tooltip="View and edit Profile",
                    style=ft.ButtonStyle(color={"": DARK}),
                ),
                ft.Text(
                    "Username",
                    color="white",
                    size=20,
                    weight=ft.FontWeight.W_400,
                ),
                stats_box,
            ],
        ),
    )

    footer = ft.Container(
        expand=True,
        bgcolor=BG,
        padding=ft.padding.only(top=30, left=60, right=60),
        border_radius=ft.border_radius.only(
            top_left=0,
            top_right=0,
        ),
        content=ft.Column(
            spacing=8,
            controls=[
                ft.Row(
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    controls=[
                         ft.TextButton(
                            "GROUPS",
                            on_click=go_home,
                            style=ft.ButtonStyle(color={"":DARK},
                            text_style=ft.TextStyle(size=16, weight=ft.FontWeight.W_500),
                            ),
                         ),
                        ft.Text(
                            "INDIVIDUAL EXPENSE",
                            color=DARK,
                            size=16,
                            weight=ft.FontWeight.W_700,
                         
                        ),
                    ],
                ),
            ],
        ),
    )

    layout = ft.Column(
        expand=True,
        spacing=0,
        controls=[
            header,
            footer,
        ],
    )

    return ft.View(
        route="/home2",
        padding=0,
        bgcolor=BG,
        controls=[layout],
    )

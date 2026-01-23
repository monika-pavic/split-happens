import flet as ft

DARK = "#004647"
SEA = "#3BBDB3"
BG = "#EAFFFD"

def HomeView(page: ft.Page):

    def go_profile(e):
        page.go("/profile")
    
    def go_home2(e):
        page.go("/home2")

    def go_createGroup(e):
        page.go("/createGroup")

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
                        ft.Text("1500€", color=DARK, size=24, weight="bold"),
                    ]
                ),
                ft.Column(
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Text("You owe", color=DARK, size=16),
                        ft.Text("750€", color=DARK, size=24, weight="bold"),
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
                        ft.Text(
                            "GROUPS",
                            color=DARK,
                            size=16,
                            weight=ft.FontWeight.W_700,
                        ),
                        ft.TextButton(
                            "INDIVIDUAL EXPENSE",
                            on_click=go_home2,
                            style=ft.ButtonStyle(color={"":DARK},
                            text_style=ft.TextStyle(size=16, weight=ft.FontWeight.W_500),
                            ),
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
        route="/home",
        padding=0,
        bgcolor=BG,
        floating_action_button=ft.FloatingActionButton(
            icon=ft.Icons.ADD,
            bgcolor=DARK,
            shape=ft.StadiumBorder(),
            content=ft.Icon(ft.Icons.ADD, color="white"),
            tooltip="Create new group",
            on_click=go_createGroup,
        ),
        controls=[layout],
    )

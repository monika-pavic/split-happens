import flet as ft
from controller.user_service import *

DARK = "#004647"
SEA = "#3BBDB3"
BG = "#EAFFFD"


def HomeView(page: ft.Page):

    get_all_users(page) # for test purposes if endpoint works

    def go_profile(e):
        page.go("/profile")

    def go_home2(e):
        page.go("/home2")

    def go_createGroup(e):
        page.go("/createGroup")

    def go_group_expense(e):
        page.go("/groupExpense")

    user = get_current_user(page)

    if not user:
        page.go("/login")
    
    username_text = ft.Text(
        user.email, # change later to username!!
        color="white",
        size=20,
        weight=ft.FontWeight.W_400,
    )


    groups = [ # endpoint groups/my here!!
        {
            "icon": ft.Icons.PUBLIC,
            "name": "Brot Bres",
            "subtitle": "You owe Johannes",
            "amount": 40.00,
        },
        {
            "icon": ft.Icons.BEACH_ACCESS,
            "name": "Ab in den Süden",
            "subtitle": "You are settled up",
            "amount": 0.00,
        },
        {
            "icon": ft.Icons.GROUP,
            "name": "Gruppe ohne Maya",
            "subtitle": "You owe Monika",
            "amount": 18.70,
        },
        {
            "icon": ft.Icons.MOVIE,
            "name": "MI7",
            "subtitle": "You are owed money",
            "amount": -420.00,
        },
        {
            "icon": ft.Icons.HOTEL,
            "name": "Übernachtungsparty",
            "subtitle": "You owe Sonja",
            "amount": 13.37,
        },
        {
            "icon": ft.Icons.RESTAURANT,
            "name": "Dinner Crew",
            "subtitle": "You owe Johannes",
            "amount": 22.01,
        },
        {
            "icon": ft.Icons.DIRECTIONS_CAR,
            "name": "Roadtrip 2025",
            "subtitle": "You are owed money",
            "amount": -666.00,
        },
    ]

    def group_card(group: dict):
        return ft.Container(
            bgcolor="white",
            border_radius=16,
            padding=ft.padding.symmetric(horizontal=16, vertical=14),
            border=ft.border.all(1, "#E6F2F1"),
            on_click=go_group_expense,
            content=ft.Row(
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                controls=[
                    ft.Row(
                        spacing=14,
                        vertical_alignment=ft.CrossAxisAlignment.CENTER,
                        controls=[
                            ft.Container(
                                width=52,
                                height=52,
                                border_radius=26,
                                border=ft.border.all(3, SEA),
                                alignment=ft.alignment.center,
                                content=ft.Icon(
                                    group["icon"],
                                    size=28,
                                    color=DARK,
                                ),
                            ),
                            ft.Column(
                                spacing=4,
                                controls=[
                                    ft.Text(
                                        group["name"],
                                        color="#4E4E4E",
                                        size=16,
                                        weight=ft.FontWeight.W_700,
                                    ),
                                    ft.Text(
                                        group["subtitle"],
                                        color="#7A8B8B",
                                        size=12,
                                    ),
                                ],
                            ),
                        ],
                    ),
                    ft.Text(
                        f"{abs(group['amount']):.2f}€",
                        color="#4E4E4E",
                        size=26,
                        weight=ft.FontWeight.W_700,
                    ),
                ],
            ),
        )

    groups_list = ft.ListView(
        spacing=14,
        expand=True,
        controls=[group_card(g) for g in groups],
    )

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
                        ft.Text("Amount of groups", color=DARK, size=16),
                        ft.Text(str(len(groups)), color=DARK, size=24, weight="bold"),
                    ],
                ),
                ft.Column(
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Text("Total balance", color=DARK, size=16),
                        ft.Text("40.00€", color=DARK, size=24, weight="bold"),
                    ],
                ),
            ],
        ),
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
                username_text,
                stats_box,
            ],
        ),
    )

    footer = ft.Container(
        expand=True,
        bgcolor=BG,
        padding=ft.padding.only(top=30, left=60, right=60),
        content=ft.Column(
            expand=True,
            spacing=14,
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
                            style=ft.ButtonStyle(
                                color={"": DARK},
                                text_style=ft.TextStyle(
                                    size=16,
                                    weight=ft.FontWeight.W_500,
                                ),
                            ),
                        ),
                    ],
                ),
                groups_list,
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

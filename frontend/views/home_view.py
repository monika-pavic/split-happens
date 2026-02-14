import flet as ft
from controller.user_service import *
from controller.group_service import get_my_groups 

DARK = "#004647"
SEA = "#3BBDB3"
BG = "#EAFFFD"


def HomeView(page: ft.Page):

    get_all_users(page)  # for test purposes if endpoint works

    def go_profile(e):
        page.go("/profile")

    def go_home2(e):
        page.go("/home2")

    def go_createGroup(e):
        page.go("/createGroup")

    def go_group_expense(group_id: int):
        # groupExpense View kann dann page.session.get("group_id") lesen
        page.session.set("group_id", group_id)
        page.go("/groupExpense")

    user = get_current_user(page)
    if not user:
        page.go("/login")

    username_text = ft.Text(
        user.username,
        color="white",
        size=20,
        weight=ft.FontWeight.W_400,
    )

    my_groups = get_my_groups(page)

    def euro(x: float) -> str:
        return f"{x:.2f}€"

    total_balance = sum(g.userbalance for g in my_groups)

    def subtitle_for_balance(b: float) -> str:
        if b < 0:
            return "You owe"
        if b > 0:
            return "You are owed"
        return "Settled up"

    def group_card(g):
        # g ist MyGroupResponse: id, title, member_count, userbalance
        subtitle = subtitle_for_balance(g.userbalance)

        return ft.Container(
            bgcolor="white",
            border_radius=16,
            padding=ft.padding.symmetric(horizontal=16, vertical=14),
            border=ft.border.all(1, "#E6F2F1"),
            on_click=lambda e: go_group_expense(g.id),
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
                                    ft.Icons.GROUP,  # optional: fix icon
                                    size=28,
                                    color=DARK,
                                ),
                            ),
                            ft.Column(
                                spacing=4,
                                controls=[
                                    ft.Text(
                                        g.title,
                                        color="#4E4E4E",
                                        size=16,
                                        weight=ft.FontWeight.W_700,
                                    ),
                                    ft.Text(
                                        f"{subtitle} • {g.member_count} members",
                                        color="#7A8B8B",
                                        size=12,
                                    ),
                                ],
                            ),
                        ],
                    ),
                    ft.Text(
                        euro(abs(g.userbalance)),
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
        controls=[group_card(g) for g in my_groups],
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
                        ft.Text(str(len(my_groups)), color=DARK, size=24, weight="bold"),
                    ],
                ),
                ft.Column(
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Text("Total balance", color=DARK, size=16),
                        ft.Text(euro(total_balance), color=DARK, size=24, weight="bold"),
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

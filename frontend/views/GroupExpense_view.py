import flet as ft
from controller.Settlement_service import get_group_balance

DARK = "#004647"
SEA = "#3BBDB3"
BG = "#EAFFFD"
CARD_BG = "#FFFFFF"
MUTED = "#7A8B8B"


def GroupExpenseView(page: ft.Page):

    group_id = page.session.get("group_id") or 1
    group_name = page.session.get("groupname") or f"Group {group_id}"

    expenses = [
        {"icon": ft.Icons.DIRECTIONS_CAR, "title": "Tank", "added_by": "Johannes", "date": "24.01.2026", "amount": 20.00},
        {"icon": ft.Icons.RESTAURANT, "title": "15 mit Reis", "added_by": "Moni", "date": "01.01.2026", "amount": 15.00},
        {"icon": ft.Icons.RESTAURANT, "title": "Sushi Date", "added_by": "Sonja", "date": "14.12.2025", "amount": 5.00},
    ]

    # (Balance kommt später über neuen Endpoint – bis dahin hardcoded)
    total_balance = 40.00

    def euro(x: float) -> str:
        return f"{x:,.2f}€".replace(",", "X").replace(".", ",").replace("X", ".")

    def go_home(e):
        page.go("/home")

    def go_settleUp1(e):
        page.go("/settleUpWho")

    def go_addExpense(e):
        page.go("/addExpense")

    def go_group(e):
        page.go("/group")

    balance_box = ft.Container(
        bgcolor="white",
        border_radius=18,
        padding=ft.padding.symmetric(horizontal=26, vertical=18),
        width=min(620, page.width - 60) if page.width else 620,
        content=ft.Column(
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=6,
            controls=[
                ft.Text("Balance", size=14, color="#6F7C7C"),
                ft.Text(euro(total_balance), size=34, weight=ft.FontWeight.W_800, color=DARK),
            ],
        ),
        shadow=ft.BoxShadow(
            blur_radius=18,
            spread_radius=1,
            color=ft.Colors.with_opacity(0.12, "black"),
            offset=ft.Offset(0, 6),
        ),
    )

    header = ft.Container(
        bgcolor=SEA,
        padding=ft.padding.only(top=40, bottom=25, left=16, right=16),
        border_radius=ft.border_radius.only(bottom_left=80, bottom_right=80),
        content=ft.Stack(
            expand=True,
            controls=[
                ft.IconButton(
                    icon=ft.Icons.ARROW_BACK,
                    icon_color="white",
                    on_click=go_home,
                    left=12,
                    top=12,
                ),
                ft.Column(
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    spacing=14,
                    controls=[
                        ft.Text("SPLIT HAPPENS", color="white", size=28, weight=ft.FontWeight.W_500),
                        ft.IconButton(
                            icon=ft.Icons.PUBLIC,
                            icon_size=90,
                            bgcolor="white",
                            on_click=go_group,
                            style=ft.ButtonStyle(color={"": DARK}),
                        ),
                        ft.Text(group_name, color="white", size=20),
                        ft.Container(height=6),
                        balance_box,
                    ],
                ),
            ],
        ),
    )

    def expense_card(item: dict):
        return ft.Container(
            bgcolor=CARD_BG,
            border_radius=16,
            padding=ft.padding.symmetric(horizontal=18, vertical=14),
            border=ft.border.all(1, BG),
            content=ft.Row(
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                controls=[
                    ft.Row(
                        spacing=14,
                        controls=[
                            ft.Container(
                                width=44,
                                height=44,
                                border_radius=12,
                                bgcolor=BG,
                                alignment=ft.alignment.center,
                                content=ft.Icon(item["icon"], size=26, color=DARK),
                            ),
                            ft.Column(
                                spacing=4,
                                controls=[
                                    ft.Text(item["title"], size=16, weight=ft.FontWeight.W_700, color="#4E4E4E"),
                                    ft.Text(f"Added by {item['added_by']}", size=12, color=MUTED),
                                ],
                            ),
                        ],
                    ),
                    ft.Column(
                        horizontal_alignment=ft.CrossAxisAlignment.END,
                        spacing=6,
                        controls=[
                            ft.Text(item["date"], size=11, color="#9AA6A6"),
                            ft.Text("Total Expense", size=12, color="#6F7C7C"),
                            ft.Text(euro(item["amount"]), size=26, weight=ft.FontWeight.W_700),
                        ],
                    ),
                ],
            ),
        )

    expenses_list = ft.ListView(
        spacing=14,
        padding=ft.padding.only(bottom=110),
        expand=True,
        controls=[expense_card(e) for e in expenses],
    )

    settle_button = ft.Container(
        bgcolor=DARK,
        border_radius=24,
        padding=ft.padding.symmetric(horizontal=26, vertical=10),
        content=ft.Text("Settle up", color="white", size=14, weight=ft.FontWeight.W_600),
    )

    add_button = ft.Container(
        width=56,
        height=46,
        bgcolor=DARK,
        border_radius=28,
        alignment=ft.alignment.center,
        content=ft.Icon(ft.Icons.ADD, color="white"),
    )

    button_actions = ft.Stack(
        controls=[
            ft.Container(
                left=20,
                bottom=22,
                content=ft.GestureDetector(on_tap=go_settleUp1, content=settle_button),
            ),
            ft.Container(
                right=20,
                bottom=22,
                content=ft.GestureDetector(on_tap=go_addExpense, content=add_button),
            ),
        ]
    )

    content = ft.Container(
        expand=True,
        bgcolor=BG,
        padding=ft.padding.only(top=24, left=20, right=20),
        border_radius=ft.border_radius.only(top_left=80, top_right=80),
        alignment=ft.alignment.top_center,
        content=ft.Container(
            width=620,
            expand=True,
            content=ft.Stack(expand=True, controls=[expenses_list, button_actions]),
        ),
    )

    layout = ft.Column(expand=True, spacing=0, controls=[header, content])

    return ft.View(
        route="/groupExpense",
        padding=0,
        bgcolor=BG,
        controls=[layout],
    )

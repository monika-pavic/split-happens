import flet as ft

DARK = "#004647"
SEA = "#3BBDB3"
BG = "#EAFFFD"
CARD_BG = "#FFFFFF"
MUTED = "#7A8B8B"


def GroupExpenseView(page: ft.Page):

#hardcode präsi
    group_name = "Brot Bres"
    members = ["Maya", "Poli", "Sonja", "Moni", "Johannes"]

    # Beispiel 
    expenses = [
        {"icon": ft.Icons.DIRECTIONS_CAR, "title": "Car", "added_by": "Johannes", "date": "November 3, 2019", "amount": 18.50},
        {"icon": ft.Icons.RESTAURANT, "title": "Food", "added_by": "Maya", "date": "November 3, 2019", "amount": 9.20},
        {"icon": ft.Icons.RESTAURANT, "title": "Food", "added_by": "Sonja", "date": "November 4, 2019", "amount": 7.30},
    ]

    def euro(x: float) -> str:
        return f"{x:,.2f}€".replace(",", "X").replace(".", ",").replace("X", ".")
    
    def go_home(e):
        page.go("/home")

    def go_settleUp1(e):
        page.go("/settleUpWho")

    def go_addExpense(e):
        page.go("/addExpense")

    actions_row = ft.Row(
        alignment=ft.MainAxisAlignment.SPACE_AROUND,
        controls=[
            ft.Column(
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                controls=[
                    ft.ElevatedButton(
                        text="Settle up",
                        bgcolor=DARK,
                        color="white",
                        width=160,
                        height=44,
                        on_click=go_settleUp1,
                        style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=22)),
                    ),
                ],
            ),
            ft.Column(
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                controls=[
                    ft.ElevatedButton(
                        text="Add new Expense",
                        bgcolor=DARK,
                        color="white",
                        width=160,
                        height=44,
                        on_click=go_addExpense,
                        style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=22)),
                    ),
                ],
            ),
        ],
    )

    header = ft.Container(
        bgcolor=SEA,
        padding=ft.padding.only(top=30, bottom=20),
        border_radius=ft.border_radius.only(
            bottom_left=80,
            bottom_right=80,
        ),
        content=ft.Stack(
            controls=[
                ft.IconButton(
                    icon=ft.Icons.ARROW_BACK,
                    icon_color="white",
                    on_click=go_home,
                    left=12,
                    top=0,
                ),
                ft.Column(
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    spacing=15,
                    controls=[
                        ft.Text(
                            "SPLIT HAPPENS",
                            color="white",
                            size=28,
                            weight=ft.FontWeight.W_500,
                        ),
                        ft.Icon(
                            name=ft.Icons.PUBLIC,
                            size=90,
                            color="white",
                        ),
                        ft.Text(
                            group_name,
                            color="white",
                            size=20,
                        ),
                        actions_row,
                    ],
                ),
            ]
        ),
    )

    def expense_card(item: dict):
        return ft.Container(
            bgcolor=CARD_BG,
            border_radius=16,
            padding=ft.padding.symmetric(horizontal=18, vertical=14),
            border=ft.border.all(1, "#E6F2F1"),
            content=ft.Row(
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                controls=[
                    ft.Row(
                        spacing=14,
                        vertical_alignment=ft.CrossAxisAlignment.CENTER,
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
                            ft.Text("You Owe", size=12, color="#6F7C7C"),
                            ft.Text(
                                euro(item["amount"]),
                                size=26,
                                weight=ft.FontWeight.W_700,
                                color="#4E4E4E",
                            ),
                        ],
                    ),
                ],
            ),
        )

    expenses_list = ft.Column(
        spacing=14,
        controls=[expense_card(e) for e in expenses],
    )

    content = ft.Container(
        expand=True,
        bgcolor=BG,
        padding=ft.padding.only(top=30, left=20, right=20),
        alignment=ft.alignment.top_center,
        border_radius=ft.border_radius.only(
            top_left=80,
            top_right=80,
        ),
        content=ft.Container(
            width=520,  
            content=expenses_list,
        ),
    )

    layout = ft.Column(
        expand=True,
        spacing=0,
        controls=[
            header,
            content,
        ],
    )

    return ft.View(
        route="/groupExpense",
        padding=0,
        bgcolor=BG,
        controls=[layout],
    )


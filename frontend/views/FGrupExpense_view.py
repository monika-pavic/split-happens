import flet as ft

DARK = "#004647"
SEA = "#3BBDB3"
BG = "#EAFFFD"
CARD_BG = "#FFFFFF"
MUTED = "#7A8B8B"


def FGroupExpenseView(page: ft.Page):

    # hardcode präsi
    group_name = "Ab in den Süden"

    def go_home(e):
        page.go("/fake2")

    # def go_settleUp1(e):
    #     page.go("/settleUpWho")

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
                        # on_click=go_settleUp1,
                        style=ft.ButtonStyle(
                            shape=ft.RoundedRectangleBorder(radius=22)
                        ),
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
                        #on_click=go_addExpense,
                        style=ft.ButtonStyle(
                            shape=ft.RoundedRectangleBorder(radius=22)
                        ),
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

    return ft.View(
        route="/fake1",
        padding=0,
        bgcolor=BG,
        controls=[
            ft.Column(
                expand=True,
                controls=[
                    header,
                    ft.Container(height=20)
                ],
            )
        ],
    )

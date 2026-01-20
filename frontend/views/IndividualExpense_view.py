import flet as ft

DARK = "#004647"
SEA = "#3BBDB3"
BG = "#EAFFFD"

def IndividualExpenseView(page: ft.Page):

# to do: Finish me! (only copied from GroupExpenseView for now)

    def go_home(e):
        page.go("/home")
    
    def go_profile(e):
        page.go("/profile")

    def go_settleUp1(e):
        page.go("/settleUp1")

    actions_row = ft.Row(
        alignment=ft.MainAxisAlignment.SPACE_AROUND,
        controls=[
            ft.Column(
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                controls=[
                    ft.Text(
                        "You owe",
                        color="white",
                        size=20,
                    ),
                    ft.ElevatedButton(
                        text="Settle up",
                        bgcolor=DARK,
                        color="white",
                        width=160,
                        on_click=go_settleUp1,
                    ),
                ],
            ),
            ft.Column(
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                controls=[
                    ft.Text(
                        "500€",
                        color="white",
                        size=20,
                    ),
                    ft.ElevatedButton(
                        text="Add new Expense",
                        bgcolor=DARK,
                        color="white",
                        width=160,
                    ),
                ],
            ),
        ],
    )

    header = ft.Container(
        padding=ft.padding.only(top=30, bottom=15),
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
                    tooltip="View and edit Profile",
                    style=ft.ButtonStyle(color={"": DARK}),
                ),
                ft.Text(
                    "Groupname",  # get groupname from backend!!
                    color="white",
                    size=20,
                    weight=ft.FontWeight.W_400,
                ),
                actions_row,
            ],
        ),
    )

    body = ft.Container(
        expand=True,
        bgcolor=SEA,
        content=header,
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
            body,  # Ebene 0
            ft.Container(
                alignment=ft.alignment.bottom_center,
                content=footer,
            ),
            header,  # oberste Ebene
        ],
    )

    return ft.View(
        route="/individualExpense",
        padding=0,
        controls=[layout],
    )

import flet as ft

DARK = "#004647"
SEA = "#3BBDB3"
BG = "#EAFFFD"

def IndividualExpenseView(page: ft.Page):

# to do: Finish me! (only copied from GroupExpenseView for now)

    def go_home(e):
        page.go("/home")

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
                        "Groupname",
                        color="white",
                        size=20,
                    ),
                    actions_row,
                ],
            ),
        ]
    ),
)

    content = ft.Container(
    expand=True,
    padding=ft.padding.only(top=30, left=20, right=20),
    alignment=ft.alignment.top_center,
    border_radius=ft.border_radius.only(
        top_left=80,
        top_right=80,
    ),
    content=ft.Text(
            ft.Text("Nothing to see here yet :)"), # Implement function to add expenses
    size=16,
    color=DARK,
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
        route="/individualExpense",
        padding=0,
        controls=[layout],
    )

import flet as ft
from ui_components.logo import ShowLogo


BG = "#E7FFFD"
DARK = "#004647"
TEXTFIELD = "#ECECEC"
SEA = "#3BBDB3"
ORANGE = "#DE7A22"
TEXT = "#000000"
CIRCLES = "#E6E6E6"

def addExpenseView(page: ft.Page):

    page.bgcolor = BG

    def go_home(e):
        page.go("/groupExpense")

    content_width = min(page.width - 60, 420) if page.width else 420
    content_width = max(280, content_width)

    member_fields: list[ft.TextField] = []
    members_list = ft.Column(spacing=10)

    def make_member_field():
        tf = ft.TextField(
            hint_text="email@example.com",
            bgcolor=TEXTFIELD,
            border_radius=6,
            border_color="transparent",
            width=content_width - 140,  
            height=40,
            text_size=13,
            content_padding=ft.padding.symmetric(horizontal=12, vertical=10),
            keyboard_type=ft.KeyboardType.EMAIL,
        )
        return tf

    def add_member_field(e=None):
        tf = make_member_field()
        member_fields.append(tf)
        members_list.controls.append(tf)
        page.update()

    add_member_btn = ft.Container(
        height=40,
        width=120,
        bgcolor=SEA,
        border_radius=6,
        alignment=ft.alignment.center,
        content=ft.TextButton(
            "Add member",
            on_click=add_member_field,
            style=ft.ButtonStyle(
                color={"": "white"},
                text_style=ft.TextStyle(size=12, weight=ft.FontWeight.W_600),
            ),
        ),
    )

    add_member_field()

    expense_name = ft.TextField(
        hint_text="Name of the expense",
        bgcolor=TEXTFIELD,
        border_radius=6,
        border_color="transparent",
        width=content_width,
        height=44,
        text_size=13,
        content_padding=ft.padding.symmetric(horizontal=12, vertical=10),
    )

    date_field = ft.TextField(
        value="Today",
        bgcolor=TEXTFIELD,
        border_radius=6,
        border_color="transparent",
        width=160,
        height=36,
        text_size=12,
        content_padding=ft.padding.symmetric(horizontal=10, vertical=8),
    )

    amount_field = ft.TextField(
        hint_text="0.00",
        keyboard_type=ft.KeyboardType.NUMBER,
        bgcolor=TEXTFIELD,
        border_radius=6,
        border_color="transparent",
        width=160,
        height=36,
        text_size=12,
        content_padding=ft.padding.symmetric(horizontal=10, vertical=8),
    )

    amount_row = ft.Row(
        spacing=10,
        vertical_alignment=ft.CrossAxisAlignment.CENTER,
        alignment=ft.MainAxisAlignment.START,
        controls=[
            ft.Container(
                width=34,
                height=34,
                alignment=ft.alignment.center,
                bgcolor=TEXTFIELD,
                border_radius=6,
                content=ft.Text("€", size=14, color=DARK),
            ),
            amount_field,
        ],
    )

    def centered(block):
        return ft.Row(alignment=ft.MainAxisAlignment.CENTER, controls=[block])


    return ft.View(
        route="/addExpense",
        bgcolor=BG,
        padding=0,
        controls=[
            ft.Column(
                expand=True,
                controls=[
                    ft.Container(
                        padding=ft.padding.only(left=12, top=12, right=12),
                        content=ft.Row(
                            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                            vertical_alignment=ft.CrossAxisAlignment.CENTER,
                            controls=[
                                ft.Row(
                                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                                    controls=[
                                        ft.IconButton(
                                            icon=ft.Icons.ARROW_BACK,
                                            icon_color=SEA,
                                            on_click=go_home,
                                        ),
                                        ft.Text(
                                            "Add Expense",
                                            color=SEA,
                                            size=18,
                                            weight=ft.FontWeight.W_600,
                                        ),
                                    ],
                                ),
                                ShowLogo(width=80, height=80),
                            ],
                        ),
                    ),

                    ft.Container(height=10),

                    centered(
                        ft.Column(
                            spacing=18,
                            horizontal_alignment=ft.CrossAxisAlignment.START,
                            controls=[
                                ft.Column(
                                    spacing=10,
                                    controls=[
                                        ft.Row(
                                            spacing=10,
                                            vertical_alignment=ft.CrossAxisAlignment.CENTER,
                                            controls=[
                                                ft.Text("With you and", size=13, color=DARK),
                                                add_member_btn,
                                            ],
                                        ),
                                        members_list,
                                    ],
                                ),

                                expense_name,
                                date_field,
                                amount_row,

                                ft.Text(
                                    "Paid by YOU and split EQUALLY",
                                    size=12,
                                    color=DARK,
                                ),
                            ],
                        )
                    ),

                    ft.Container(expand=True),

                    ft.Container(
                        padding=ft.padding.all(20),
                        alignment=ft.alignment.center,
                        content=ft.Container(
                            height=48,
                            width=220,
                            bgcolor=SEA,
                            border_radius=6,
                            content=ft.TextButton(
                                "Done",
                                on_click=go_home,
                                style=ft.ButtonStyle(
                                    color={"": "white"},
                                    text_style=ft.TextStyle(
                                        size=14, weight=ft.FontWeight.W_500
                                    ),
                                ),
                            ),
                        ),
                    ),
                ],
            ),
        ],
    )

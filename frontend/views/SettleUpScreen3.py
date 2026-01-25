import flet as ft

BG = "#E7FFFD"
DARK = "#004647"
TEXTFIELD = "#ECECEC"
SEA = "#3BBDB3"
ORANGE = "#DE7A22"
TEXT = "#000000"
CIRCLES = "#E6E6E6"
SANDSTONE ="#F4CC70"

def SettleUpWho(page: ft.Page):

    def go_back(e):
        page.go("/groupExpense")
    def go_settle_with(name: str):
        def _handler(e):
            page.go("/settleUp1")
        return _handler


    content_width = 520
    if page.width:
        content_width = min(page.width - 40, 520)
        content_width = max(280, content_width)

    def person_card(initial: str, initial_color: str, name: str, email: str, status: str, amount: str, amount_color: str):
        return ft.Container(
            width=content_width,
            bgcolor="white",
            border_radius=12,
            padding=ft.padding.symmetric(horizontal=18, vertical=16),
            border=ft.border.all(1, "#DCEDEC"),
            ink=True,  
            on_click=go_settle_with(name),
            content=ft.Row(
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                controls=[
                    ft.Container(
                        width=54,
                        height=54,
                        bgcolor=CIRCLES,
                        border_radius=27,
                        alignment=ft.alignment.center,
                        content=ft.Text(
                            initial,
                            size=22,
                            weight=ft.FontWeight.W_700,
                            color=initial_color,
                        ),
                    ),
                    ft.Container(width=14),
                    ft.Column(
                        spacing=4,
                        expand=True,
                        controls=[
                            ft.Text(name, size=16, color=TEXT, weight=ft.FontWeight.W_600),
                            ft.Text(email, size=12, color="#8A8A8A"),
                        ],
                    ),
                    ft.Column(
                        horizontal_alignment=ft.CrossAxisAlignment.END,
                        spacing=2,
                        controls=[
                            ft.Text(status, size=12, color=amount_color, weight=ft.FontWeight.W_600),
                            ft.Text(amount, size=22, color=amount_color, weight=ft.FontWeight.W_700),
                        ],
                    ),
                ],
            ),
        )

    return ft.View(
        route="/settleUpSelect",
        bgcolor=BG,
        padding=0,
        controls=[
            ft.Column(
                expand=True,
                controls=[
                    ft.Container(
                        padding=ft.padding.only(left=12, top=12, right=12),
                        content=ft.Row(
                            vertical_alignment=ft.CrossAxisAlignment.CENTER,
                            controls=[
                                ft.IconButton(
                                    icon=ft.Icons.ARROW_BACK,
                                    icon_color=SEA,
                                    on_click=go_back,
                                ),
                                ft.Text(
                                    "Settle Up",
                                    color=SEA,
                                    size=18,
                                    weight=ft.FontWeight.W_600,
                                ),
                            ],
                        ),
                    ),

                    ft.Container(height=10),
                    ft.Container(
                        alignment=ft.alignment.center,
                        padding=ft.padding.only(top=10, bottom=18),
                        content=ft.Text(
                            "Who do you want to settle up with?",
                            size=16,
                            color="#5B5B5B",
                            weight=ft.FontWeight.W_500,
                        ),
                    ),
                    ft.Container(
                        alignment=ft.alignment.top_center,
                        content=ft.Column(
                            width=content_width,
                            spacing=16,
                            controls=[
                                person_card(
                                    initial="S",
                                    initial_color=ORANGE,
                                    name="Sonja",
                                    email="sonjaebel@gmail.com",
                                    status="You owe",
                                    amount="5.00€",
                                    amount_color=ORANGE,
                                ),
                                person_card(
                                    initial="M",
                                    initial_color=SEA,
                                    name="Monika",
                                    email="monikapavic@gmail.com",
                                    status="You owe",
                                    amount="15.00€",
                                    amount_color=DARK,
                                ),
                                person_card(
                                    initial="J",
                                    initial_color=SANDSTONE,
                                    name="Johannes",
                                    email="johannes@gmail.com",
                                    status="You owe",
                                    amount="20.00€",
                                    amount_color=SANDSTONE,
                                ),
                            ],
                        ),
                    ),

                    ft.Container(expand=True),
                ],
            )
        ],
    )

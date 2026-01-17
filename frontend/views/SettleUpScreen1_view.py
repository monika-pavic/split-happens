import flet as ft

BG = "#E7FFFD"
DARK = "#004647"
TEXTFIELD = "#ECECEC"
SEA = "#3BBDB3"
ORANGE ="#DE7A22"
TEXT = "#000000"

def SettleUp1View(page: ft.Page):
    def go_back(e):
        page.go("/home")  

    def on_settle(e):
        print("Settle Up clicked")
        #page.go(/settleup2)
    return ft.View(
        route="/home1",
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
                                ft.Text(
                                    "Settle Up",
                                    color=SEA,
                                    size=18,
                                    weight=ft.FontWeight.W_600,
                                ),
                            ],
                        ),
                    ),
                    ft.Container(
                        padding=ft.padding.only(top=8),
                        content=ft.Row(
                            alignment=ft.MainAxisAlignment.CENTER,
                            controls=[
                                ft.Text(
                                    "You owe Maya Palmer",
                                    size=14,
                                    color= TEXT,
                                ),
                                ft.Text(
                                    "500€",
                                    size=14,
                                    color= ORANGE,
                                    weight=ft.FontWeight.W_700,
                                ),
                            ],
                        ),
                    ),
                    ft.Container(
                        padding=ft.padding.only(top=20),
                        content=ft.Row(
                            alignment=ft.MainAxisAlignment.CENTER,
                            spacing=28,
                            controls=[
                                ft.Container(
                                    width=58,
                                    height=58,
                                    bgcolor="#E6E6E6",
                                    border_radius=29,
                                    content=ft.Row(
                                        alignment=ft.MainAxisAlignment.CENTER,
                                        vertical_alignment=ft.CrossAxisAlignment.CENTER,
                                        controls=[
                                            ft.Text(
                                                "M",
                                                size=22,
                                                color=SEA,
                                                weight=ft.FontWeight.W_700,
                                            )
                                        ],
                                    ),
                                ),
                            
                                ft.Container(
                                    width=58,
                                    height=58,
                                    bgcolor="#E6E6E6",
                                    border_radius=29,
                                    content=ft.Row(
                                        alignment=ft.MainAxisAlignment.CENTER,
                                        vertical_alignment=ft.CrossAxisAlignment.CENTER,
                                        controls=[
                                            ft.Text(
                                                "S",
                                                size=22,
                                                color=ORANGE,
                                                weight=ft.FontWeight.W_700,
                                            )
                                        ],
                                    ),
                                ),
                            ],
                        ),
                    ),

                    ft.Container(expand=True), 

                
                    ft.Container(
                        padding=ft.padding.only(left=18, right=18, bottom=24),
                        content=ft.Container(
                            height=48,
                            bgcolor=SEA,
                            border_radius=6,
                            content=ft.TextButton(
                                "Settle Up",
                                on_click=on_settle,
                                style=ft.ButtonStyle(
                                    color={"": "white"},
                                    text_style=ft.TextStyle(
                                        size=14,
                                        weight=ft.FontWeight.W_500,
                                    ),
                                ),
                            ),
                        ),
                    ),
                ],
            )
        ],
    )
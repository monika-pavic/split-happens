import flet as ft

DARK= "#004647"
SEA= "#3BBDB3"
BG= "#EAFFFD"


def HomeView(page: ft.Page):
    # def go_profile(e):
    #     page.go("/profile")

    header = ft.Container(
        width=float("inf"),
        height=240,
        bgcolor=SEA,
        padding=ft.padding.only(left=40, right=40, top=28),
        border_radius=ft.border_radius.only(
            bottom_left=90,
            bottom_right=90
        ),
        content=ft.Column(
            spacing=14,
            controls=[
                ft.Row(
                    spacing=12,
                    vertical_alignment=ft.CrossAxisAlignment.START,
                    alignment=ft.MainAxisAlignment.CENTER,
                    controls=[
                        ft.Text(
                            "SPLIT HAPPENS",
                            color="white",
                            size=15,
                            weight=ft.FontWeight.W_500,
                        ),
                    ],
                ),
           # ft.Row()
    
            ],
        ),
    )

    return header

import flet as ft

BG = "#E7FFFD"
DARK = "#004647"
SEA = "#3BBDB3"


def SettleUp2View(page: ft.Page):

    partner_name = page.session.get("selected_partner_name") or "User"

    def go_back(e):
        page.go("/settleUp1")

    def on_done(e):
        # cleanup
        try:
            page.session.remove("selected_settlement_id")
        except Exception:
            pass
        try:
            page.session.remove("selected_partner_name")
        except Exception:
            pass
        try:
            page.session.remove("selected_amount")
        except Exception:
            pass

        page.go("/groupExpense")  # oder "/home"

    return ft.View(
        route="/settleUp2",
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

                    ft.Container(height=40),
                    ft.Row(
                        alignment=ft.MainAxisAlignment.CENTER,
                        controls=[
                            ft.Container(
                                width=120,
                                height=120,
                                bgcolor=SEA,
                                border_radius=60,
                                alignment=ft.alignment.center,
                                content=ft.Icon(
                                    ft.Icons.CHECK,
                                    color="#FFFFFF",
                                    size=64,
                                ),
                            )
                        ],
                    ),

                    ft.Container(height=26),

                    ft.Row(
                        alignment=ft.MainAxisAlignment.CENTER,
                        controls=[
                            ft.Text(
                                "Hurray!!",
                                size=22,
                                weight=ft.FontWeight.W_700,
                                color=DARK,
                            )
                        ],
                    ),

                    ft.Container(height=16),

                    ft.Row(
                        alignment=ft.MainAxisAlignment.CENTER,
                        controls=[
                            ft.Text(
                                f"Your account with {partner_name}\nhas been settled up",
                                size=13,
                                color=DARK,
                                text_align=ft.TextAlign.CENTER,
                            )
                        ],
                    ),

                    ft.Container(expand=True),

                    ft.Container(
                        padding=ft.padding.all(20),
                        alignment=ft.alignment.center,
                        content=ft.Container(
                            height=48,
                            width=260,
                            bgcolor=SEA,
                            border_radius=6,
                            content=ft.TextButton(
                                "Done",
                                on_click=on_done,
                                style=ft.ButtonStyle(
                                    color={"": "white"},
                                    text_style=ft.TextStyle(
                                        size=14, weight=ft.FontWeight.W_600
                                    ),
                                ),
                            ),
                        ),
                    ),
                ],
            ),
        ],
    )

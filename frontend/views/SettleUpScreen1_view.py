import flet as ft

from controller.settlement_service import get_settlement_detail, mark_settlement_paid

BG = "#E7FFFD"
DARK = "#004647"
TEXTFIELD = "#ECECEC"
SEA = "#3BBDB3"
ORANGE = "#DE7A22"
TEXT = "#000000"
CIRCLES = "#E6E6E6"


def SettleUp1View(page: ft.Page):

    def go_back(e):
        page.go("/settleUpSelect")  # zurück zur Auswahl

    settlement_id = page.session.get("selected_settlement_id")
    partner_name = page.session.get("selected_partner_name") or "User"
    amount_val = float(page.session.get("selected_amount") or 0)

    # optional: detail nachladen (falls du payer/receiver etc brauchst)
    detail = get_settlement_detail(page, settlement_id) if settlement_id else None
    if detail and "amount" in detail:
        try:
            amount_val = float(detail["amount"])
        except Exception:
            pass

    def on_settle(e):
        if not settlement_id:
            print("No settlement selected")
            return

        ok = mark_settlement_paid(page, settlement_id)
        if ok:
            page.go("/settleUp2")
        else:
            print("Failed to mark settlement paid")

    # initials
    left_initial = "M"  # du kannst hier später current user initial setzen
    right_initial = (partner_name[:1] if partner_name else "U").upper()

    return ft.View(
        route="/settleUp1",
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

                    ft.Container(
                        padding=ft.padding.only(top=8),
                        content=ft.Row(
                            alignment=ft.MainAxisAlignment.CENTER,
                            controls=[
                                ft.Text(f"You owe {partner_name}", size=14, color=TEXT),
                                ft.Text(
                                    f"{amount_val:.2f}€",
                                    size=14,
                                    color=ORANGE,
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
                                    bgcolor=CIRCLES,
                                    border_radius=29,
                                    content=ft.Row(
                                        alignment=ft.MainAxisAlignment.CENTER,
                                        vertical_alignment=ft.CrossAxisAlignment.CENTER,
                                        controls=[
                                            ft.Text(
                                                left_initial,
                                                size=22,
                                                color=SEA,
                                                weight=ft.FontWeight.W_700,
                                            )
                                        ],
                                    ),
                                ),
                                ft.Icon(
                                    ft.Icons.ARROW_FORWARD,
                                    size=32,
                                    color=DARK,
                                ),
                                ft.Container(
                                    width=58,
                                    height=58,
                                    bgcolor=CIRCLES,
                                    border_radius=29,
                                    content=ft.Row(
                                        alignment=ft.MainAxisAlignment.CENTER,
                                        vertical_alignment=ft.CrossAxisAlignment.CENTER,
                                        controls=[
                                            ft.Text(
                                                right_initial,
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
                        padding=ft.padding.all(20),
                        alignment=ft.alignment.center,
                        content=ft.Container(
                            height=48,
                            width=220,
                            bgcolor=SEA,
                            border_radius=6,
                            content=ft.TextButton(
                                "Settle Up",
                                on_click=on_settle,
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

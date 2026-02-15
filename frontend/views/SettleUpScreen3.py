import flet as ft

from controller.settlement_service import (
    get_pending_settlements,
    calculate_settlements,
)

BG = "#E7FFFD"
DARK = "#004647"
TEXTFIELD = "#ECECEC"
SEA = "#3BBDB3"
ORANGE = "#DE7A22"
TEXT = "#000000"
CIRCLES = "#E6E6E6"
SANDSTONE = "#F4CC70"


def SettleUpWho(page: ft.Page):

    def go_back(e):
        page.go("/groupExpense")

    def go_settle_with(settlement_id: int, partner_name: str, amount: float):
        def _handler(e):
            page.session.set("selected_settlement_id", settlement_id)
            page.session.set("selected_partner_name", partner_name)
            page.session.set("selected_amount", amount)
            page.go("/settleUp1")
        return _handler

    # ----------------------------
    # WIDTH HELPER
    # ----------------------------
    content_width = 520
    if page.width:
        content_width = min(page.width - 40, 520)
        content_width = max(280, content_width)

    # ----------------------------
    # LOAD DATA
    # ----------------------------
    group_id = page.session.get("group_id")

    settlements = []

    if group_id:
        # 🔥 WICHTIG: zuerst settlements neu berechnen
        calculate_settlements(page, group_id)

        # danach pending settlements holen
        settlements = get_pending_settlements(page, group_id) or []

    # ----------------------------
    # CARD BUILDER
    # ----------------------------
    def person_card(
        initial: str,
        initial_color: str,
        name: str,
        email: str,
        status: str,
        amount: str,
        amount_color: str,
        settlement_id: int,
        amount_float: float,
    ):
        return ft.Container(
            width=content_width,
            bgcolor="white",
            border_radius=12,
            padding=ft.padding.symmetric(horizontal=18, vertical=16),
            border=ft.border.all(1, "#DCEDEC"),
            ink=True,
            on_click=go_settle_with(settlement_id, name, amount_float),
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

    # ----------------------------
    # BUILD CARDS
    # ----------------------------
    cards: list[ft.Control] = []

    for s in settlements:
        receiver = s.get("receiver") or {}
        payer = s.get("payer") or {}

        partner_name = receiver.get("username") or receiver.get("email") or "User"
        partner_email = receiver.get("email") or ""
        amount_val = float(s.get("amount", 0) or 0)

        initial = (partner_name[:1] if partner_name else "?").upper()

        cards.append(
            person_card(
                initial=initial,
                initial_color=ORANGE,
                name=partner_name,
                email=partner_email,
                status="You owe",
                amount=f"{amount_val:.2f}€",
                amount_color=ORANGE,
                settlement_id=s["id"],
                amount_float=amount_val,
            )
        )

    if not cards:
        cards = [
            ft.Container(
                width=content_width,
                bgcolor="white",
                border_radius=12,
                padding=ft.padding.all(18),
                border=ft.border.all(1, "#DCEDEC"),
                content=ft.Text(
                    "No pending settlements",
                    size=14,
                    color="#5B5B5B",
                    weight=ft.FontWeight.W_500,
                ),
            )
        ]

    # ----------------------------
    # VIEW
    # ----------------------------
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
                            controls=cards,
                        ),
                    ),
                    ft.Container(expand=True),
                ],
            )
        ],
    )

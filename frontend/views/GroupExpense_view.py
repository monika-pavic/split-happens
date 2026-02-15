import flet as ft
from datetime import datetime

from controller.transaction_service import get_group_transactions
from controller.user_service import get_current_user

DARK = "#004647"
SEA = "#3BBDB3"
BG = "#EAFFFD"
CARD_BG = "#FFFFFF"
MUTED = "#7A8B8B"

DEFAULT_ICON = ft.Icons.MORE_HORIZ


def GroupExpenseView(page: ft.Page):

    user = get_current_user(page)
    if not user:
        page.go("/login")
        return ft.View(route="/groupExpense", controls=[])

    user_id = user.id

    my_groups = get_my_groups(page) or []
    group_id = int(page.session.get("group_id") or 1)
    group_name = page.session.get("groupname") or f"Group {group_id}"

    # ---------------- BALANCE VOM BACKEND ----------------
    balance = get_my_group_balance(page, group_id)

    if balance:
        total_balance = float(balance.amount or 0)
    else:
        total_balance = 0.0

    # Farbe je nach Balance
    if total_balance > 0:
        balance_color = "green"
    elif total_balance < 0:
        balance_color = "red"
    else:
        balance_color = DARK
    if group:
        total_balance = float(getattr(group, "userbalance", 0) or 0)
    else:
        total_balance = 0.0

    # If balance is zero, we consider the group "settled"
    is_settled = abs(total_balance) < 0.005

    def euro(x: float) -> str:
        return f"{x:,.2f}€".replace(",", "X").replace(".", ",").replace("X", ".")

    def go_home(e):
        page.go("/home")

    def go_settleUp1(e):
        page.go("/settleUpWho")

    def go_addExpense(e):
        page.go("/addExpense")

    def go_group(e):
        page.go("/group")

    balance_box = ft.Container(
        bgcolor="white",
        border_radius=18,
        padding=ft.padding.symmetric(horizontal=26, vertical=18),
        width=min(620, page.width - 60) if page.width else 620,
        content=ft.Column(
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=6,
            controls=[
                ft.Text("Balance", size=14, color="#6F7C7C"),
                ft.Text(euro(total_balance), size=34, weight=ft.FontWeight.W_800, color=DARK),
                ft.Container(height=4),
                ft.Text(
                    "Settled" if is_settled else "",
                    size=12,
                    color="#2E7D32",
                    weight=ft.FontWeight.W_600,
                ),
            ],
        ),
        shadow=ft.BoxShadow(
            blur_radius=18,
            spread_radius=1,
            color=ft.Colors.with_opacity(0.12, "black"),
            offset=ft.Offset(0, 6),
        ),
    )

    header = ft.Container(
        bgcolor=SEA,
        padding=ft.padding.only(top=40, bottom=25, left=16, right=16),
        border_radius=ft.border_radius.only(bottom_left=80, bottom_right=80),
        content=ft.Stack(
            expand=True,
            controls=[
                ft.IconButton(
                    icon=ft.Icons.ARROW_BACK,
                    icon_color="white",
                    on_click=go_home,
                    left=12,
                    top=12,
                ),
                ft.Column(
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    spacing=14,
                    controls=[
                        ft.Text("SPLIT HAPPENS", color="white", size=28, weight=ft.FontWeight.W_500),
                        ft.IconButton(
                            icon=ft.Icons.PUBLIC,
                            icon_size=90,
                            bgcolor="white",
                            on_click=go_group,
                            style=ft.ButtonStyle(color={"": DARK}),
                        ),
                        ft.Text(group_name, color="white", size=20),
                        ft.Container(height=6),
                        balance_box,
                    ],
                ),
            ],
        ),
    )

    # ---------- TRANSACTION LIST ----------
    info_text = ft.Text("", size=12, color="red")

    def _safe_username(tx) -> str:
        u = getattr(tx, "user", None)
        if not u:
            return "Unknown"
        return getattr(u, "username", None) or getattr(u, "email", None) or "Unknown"

    def _safe_date_str(tx) -> str:
        d = getattr(tx, "date", None)
        if isinstance(d, datetime):
            return d.strftime("%d.%m.%Y")
        if d is None:
            return ""
        try:
            return str(d)[:10]
        except Exception:
            return str(d)

    def settled_badge() -> ft.Control:
        return ft.Container(
            padding=ft.padding.symmetric(horizontal=10, vertical=4),
            border_radius=999,
            bgcolor="#E8F5E9",
            border=ft.border.all(1, "#C8E6C9"),
            content=ft.Text(
                "SETTLED",
                size=10,
                color="#2E7D32",
                weight=ft.FontWeight.W_700,
            ),
        )

    def expense_card(item: dict, show_settled: bool):
        # if settled, slightly grey out
        title_color = "#6F7C7C" if show_settled else "#4E4E4E"
        amount_color = "#6F7C7C" if show_settled else "#000000"

        right_controls = [
            ft.Text(item["date"], size=11, color="#9AA6A6"),
        ]

        if show_settled:
            right_controls.append(settled_badge())

        right_controls.extend([
            ft.Text("Total Expense", size=12, color="#6F7C7C"),
            ft.Text(euro(item["amount"]), size=26, weight=ft.FontWeight.W_700, color=amount_color),
        ])

        return ft.Container(
            bgcolor=CARD_BG,
            border_radius=16,
            padding=ft.padding.symmetric(horizontal=18, vertical=14),
            border=ft.border.all(1, BG),
            opacity=0.75 if show_settled else 1.0,
            content=ft.Row(
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                controls=[
                    ft.Row(
                        spacing=14,
                        controls=[
                            ft.Container(
                                width=44,
                                height=44,
                                border_radius=12,
                                bgcolor=BG,
                                alignment=ft.alignment.center,
                                content=ft.Icon(item["icon"], size=26, color=DARK),
                            ),
                            ft.Column(
                                spacing=4,
                                controls=[
                                    ft.Text(item["title"], size=16, weight=ft.FontWeight.W_700, color=title_color),
                                    ft.Text(f"Added by {item['added_by']}", size=12, color=MUTED),
                                ],
                            ),
                        ],
                    ),
                    ft.Column(
                        horizontal_alignment=ft.CrossAxisAlignment.END,
                        spacing=6,
                        controls=right_controls,
                    ),
                ],
            ),
        )

    expenses_list = ft.ListView(
        spacing=14,
        padding=ft.padding.only(bottom=110),
        expand=True,
        controls=[],
    )

    def load_transactions():
        try:
            txs = get_group_transactions(page, group_id)

            try:
                txs.sort(key=lambda x: x.date, reverse=True)
            except Exception:
                pass

            expenses_list.controls.clear()

            if not txs:
                expenses_list.controls.append(
                    ft.Container(
                        padding=ft.padding.only(top=14),
                        content=ft.Text("No expenses yet.", color=MUTED, size=13),
                    )
                )
            else:
                # split into two sections if settled:
                # newest first stays same, but we label cards
                for tx in txs:
                    item = {
                        "icon": DEFAULT_ICON,
                        "title": getattr(tx, "purpose", "") or "Expense",
                        "added_by": _safe_username(tx),
                        "date": _safe_date_str(tx),
                        "amount": float(getattr(tx, "amount", 0) or 0),
                    }
                    expenses_list.controls.append(expense_card(item, show_settled=is_settled))

            info_text.value = ""
            page.update()

        except Exception as e:
            info_text.value = f"Failed to load expenses: {e}"
            page.update()

    load_transactions()

    settle_button = ft.Container(
        bgcolor=DARK,
        border_radius=24,
        padding=ft.padding.symmetric(horizontal=26, vertical=10),
        content=ft.Text("Settle up", color="white", size=14, weight=ft.FontWeight.W_600),
    )

    add_button = ft.Container(
        width=56,
        height=46,
        bgcolor=DARK,
        border_radius=28,
        alignment=ft.alignment.center,
        content=ft.Icon(ft.Icons.ADD, color="white"),
    )

    button_actions = ft.Stack(
        controls=[
            ft.Container(
                left=20,
                bottom=22,
                content=ft.GestureDetector(on_tap=go_settleUp1, content=settle_button),
            ),
            ft.Container(
                right=20,
                bottom=22,
                content=ft.GestureDetector(on_tap=go_addExpense, content=add_button),
            ),
        ]
    )

    content = ft.Container(
        expand=True,
        bgcolor=BG,
        padding=ft.padding.only(top=24, left=20, right=20),
        border_radius=ft.border_radius.only(top_left=80, top_right=80),
        alignment=ft.alignment.top_center,
        content=ft.Container(
            width=620,
            expand=True,
            content=ft.Stack(
                expand=True,
                controls=[
                    ft.Column(spacing=6, controls=[info_text, expenses_list]),
                    button_actions,
                ],
            ),
        ),
    )

    layout = ft.Column(expand=True, spacing=0, controls=[header, content])

    return ft.View(
        route="/groupExpense",
        padding=0,
        bgcolor=BG,
        controls=[layout],
    )

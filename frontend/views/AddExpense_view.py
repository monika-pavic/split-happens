import flet as ft
from ui_components.logo import ShowLogo
from controller.categorie_service import get_categories
from controller.transaction_service import create_new_transaction
from models.custom_types import CategoryType
from datetime import datetime
from decimal import Decimal, InvalidOperation

BG = "#E7FFFD"
DARK = "#004647"
TEXTFIELD = "#ECECEC"
SEA = "#3BBDB3"

ICON_BY_NAME = {
    "food": ft.Icons.RESTAURANT,
    "groceries": ft.Icons.SHOPPING_CART,
    "transport": ft.Icons.DIRECTIONS_CAR,
    "travel": ft.Icons.HOTEL,
    "activities": ft.Icons.LOCAL_ACTIVITY,
    "shopping": ft.Icons.SHOPPING_BAG,
    "bills": ft.Icons.RECEIPT_LONG,
    "other": ft.Icons.MORE_HORIZ,
}
DEFAULT_ICON = ft.Icons.MORE_HORIZ


def addExpenseView(page: ft.Page):

    page.bgcolor = BG

    # ----------------------------
    # Load categories
    # ----------------------------
    try:
        categories = get_categories()
    except Exception as e:
        categories = []
        print("Error loading categories:", e)

    # ----------------------------
    # UI Elements
    # ----------------------------
    info_text = ft.Text("", color="red", size=12)

    content_width = min(page.width - 60, 420) if page.width else 420
    content_width = max(280, content_width)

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

    # ----------------------------
    # Date field (read-only)
    # ----------------------------
    date_field = ft.TextField(
        value=datetime.now().strftime("%d.%m.%Y"),
        read_only=True,
        bgcolor=TEXTFIELD,
        border_radius=6,
        border_color="transparent",
        width=160,
        height=36,
        text_size=12,
    )

    # ----------------------------
    # Category dropdown
    # ----------------------------
    initial_icon = (
        ICON_BY_NAME.get(categories[0].name.value, DEFAULT_ICON) # ICON-Mapping
        if categories
        else DEFAULT_ICON
    )
    selected_cat_icon = ft.Icon(initial_icon, size=18, color=DARK)

    def on_category_change(e: ft.ControlEvent):
        dropdown: ft.Dropdown = e.control
        if dropdown.value:
            selected_cat_icon.name = ICON_BY_NAME.get(
                dropdown.value, DEFAULT_ICON
            )
            selected_cat_icon.update()

    category_dropdown = ft.Dropdown(
        value=categories[0].name.value if categories else None,
        options=[
            ft.dropdown.Option(
                key=cat.name.value,
                text=cat.name.name,
            )
            for cat in categories
        ],
        on_change=on_category_change,
    )

    # ----------------------------
    # Member fields
    # ----------------------------
    member_fields: list[ft.TextField] = []
    members_list = ft.Column(spacing=10)

    def make_member_field():
        return ft.TextField(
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

    # ----------------------------
    # Navigation
    # ----------------------------
    def go_home(e):
        page.go("/home")
    
    def go_groupExpense(e):
        page.go("/groupExpense")

    # ----------------------------
    # DONE CLICK HANDLER
    # ----------------------------
    def done_click(e):
        try:
            date = datetime.now()

            purpose = (expense_name.value or "").strip()
            if not purpose:
                raise ValueError("Please enter a purpose.")

            amount_raw = (amount_field.value or "").strip().replace(",", ".")
            if not amount_raw:
                raise ValueError("Please enter an amount.")

            try:
                amount_decimal = Decimal(amount_raw)
            except InvalidOperation:
                raise ValueError("Invalid amount format.")

            if amount_decimal <= 0:
                raise ValueError("Amount must be greater than 0.")

            try:
                cat_name = CategoryType(category_dropdown.value)
            except Exception:
                raise ValueError("Invalid category selected.")

            payer_id = page.session.get("user_id")
            group_id = page.session.get("group_id")

            if not payer_id or not group_id:
                raise ValueError("User or group not set in session.")

            participants = [
                field.value for field in member_fields if field.value
            ]

            if not participants:
                raise ValueError("Please add at least one participant.")

            result = create_new_transaction(
                page=page,
                date=date,
                purpose=purpose,
                amount=amount_decimal,
                category=cat_name,
                participants=participants,
                group_id=group_id,
                payer_id=payer_id,
            )

            if not result:
                raise RuntimeError("Failed to create transaction.")

            go_home(e)

        except ValueError as ve:
            info_text.value = str(ve)
            page.update()

        except Exception as ex:
            print(f"Unexpected error: {ex}")
            info_text.value = "An unexpected error occurred."
            page.update()

    # ----------------------------
    # Layout helper
    # ----------------------------
    def centered(block):
        return ft.Row(
            alignment=ft.MainAxisAlignment.CENTER,
            controls=[block],
        )

    # ----------------------------
    # View
    # ----------------------------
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
                            controls=[
                                ft.Row(
                                    controls=[
                                        ft.IconButton(
                                            icon=ft.Icons.ARROW_BACK,
                                            icon_color=SEA,
                                            on_click=go_groupExpense,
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
                            controls=[
                                ft.Row(
                                    controls=[
                                        ft.Text("With you and"),
                                        add_member_btn,
                                    ],
                                ),
                                members_list,
                                expense_name,
                                category_dropdown,
                                date_field,
                                amount_field,
                                info_text,
                            ],
                        )
                    ),
                    ft.Container(expand=True),
                    ft.Container(
                        padding=20,
                        alignment=ft.alignment.center,
                        content=ft.Container(
                            height=48,
                            width=220,
                            bgcolor=SEA,
                            border_radius=6,
                            content=ft.TextButton(
                                "Done",
                                on_click=done_click,
                                style=ft.ButtonStyle(
                                    color={"": "white"},
                                ),
                            ),
                        ),
                    ),
                ],
            )
        ],
    )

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
ORANGE = "#DE7A22"
TEXT = "#000000"
CIRCLES = "#E6E6E6"

#ICON-Mapping for getting categories from backend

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

    try:
        categories = get_categories()
    except Exception as e:
        categories = []
        print("Error loading categories:", e)

    def go_groupExpense(e):
        page.go("/groupExpense")

    info_text = ft.Text("", color="red", size=12)

    def done_click(e):
        print("hallo")

        try:
            # Default date = today
            date = datetime.now()

            # Purpose prüfen
            purpose = (expense_name.value or "").strip()
            if not purpose:
                raise ValueError("Please enter a purpose or name of the expense.")

            # Amount vorbereiten
            amount_raw = (amount_field.value or "").strip().replace(",", ".")
            if not amount_raw:
                raise ValueError("Please enter an amount.")

            try:
                amount_decimal = Decimal(amount_raw)
            except InvalidOperation:
                raise ValueError("Invalid amount format. Please enter a valid number.")

            if amount_decimal <= 0:
                raise ValueError("Amount must be greater than 0.")

            # Kategorie validieren
            try:
                cat_name = CategoryType(category_dropdown.value)
            except Exception:
                raise ValueError("Invalid category selected.")

            payer_id = 1  # int(page.session.get("user_id"))
            group_id = 1

            # Teilnehmer (später dynamisch machen)
            #participants = ["1", "2"]
            participants = [field.value for field in member_fields if field.value]

            if not participants:
                raise ValueError("Please select at least one participant.")

            # Transaction erstellen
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

            # Erfolgreich → Home
            go_groupExpense(e)

        except ValueError as ve:
            info_text.value = str(ve)
            page.update()

        except Exception as ex:
            # Unerwarteter Fehler
            print(f"Unexpected error: {ex}")
            info_text.value = "An unexpected error occurred. Please try again."
            page.update()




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


    initial_icon = (
        ICON_BY_NAME.get(categories[0].name.value, ft.Icons.RESTAURANT)
        if categories
        else DEFAULT_ICON)
    selected_cat_icon = ft.Icon(initial_icon, size=18, color=DARK)


    def on_category_change(e: ft.ControlEvent):
        dropdown: ft.Dropdown = e.control
        
        if dropdown.value:
            selected_value = dropdown.value
            
            category = next(
                (c for c in categories if c.name.value == selected_value),
                None
            )

            if category:
                # user category -> Icon mapping
                selected_cat_icon.name = ICON_BY_NAME.get(category.name.value, DEFAULT_ICON)
                selected_cat_icon.update()


    category_dropdown = ft.Dropdown(
        value=categories[0].name.value if categories else None,
        options=[
            ft.dropdown.Option(
                key=cat.name.value, 
                text=cat.name.name, 
                content=ft.Row(
                    spacing=10,
                    controls=[
                        ft.Icon(

                            ICON_BY_NAME.get(cat.name.value, DEFAULT_ICON),
                            size=18,
                            color=DARK,
                        ),
                        ft.Text(cat.name.name, size=13, color=DARK),
                    ],
                ),
            )
            for cat in categories
        ],
        on_change=on_category_change,
    )



    category_row = ft.Row(
            spacing=10,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Container(
                    width=34,
                    height=34,
                    alignment=ft.alignment.center,
                    bgcolor=TEXTFIELD,
                    border_radius=6,
                    content=selected_cat_icon,
                ),
                ft.Container(
                    height=44,  
                    alignment=ft.alignment.center_left,
                    content=category_dropdown,
                ),
            ],
        )
    

    date_field = ft.TextField(
        hint_text="Today",
        #value="Today",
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

                                ft.Column(
                                    spacing=6,
                                    controls=[
                                        ft.Text("Category", size=12, color=DARK),
                                        category_row,
                                    ],
                                ),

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
                                on_click=done_click,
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

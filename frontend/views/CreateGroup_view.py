import re
import flet as ft
from controller.group_service import create_new_group
from controller.user_service import get_current_user

BG = "#EAFFFD"
SEA = "#3BBDB3"
DARK = "#004647"
CARD = "#EFFFFE"
TEXTFIELD = "#ECECEC"


def CreateGroupView(page: ft.Page):

    selected_type = {"value": "Trips"}
    selected_icon = {"value": 0}
    group_members = []  

    # ----------------------------
    # Navigation & other helper methods
    # ----------------------------

    def go_back(e):
        page.go("/home")

    def go_group_expense():
        page.go("/groupExpense")  
   
    def content_width():
        w = page.width if page.width else 420
        w = min(w - 40, 520)
        return max(280, w)

    def is_valid_email(s: str) -> bool:
        s = (s or "").strip()
        return bool(re.match(r"^[^@\s]+@[^@\s]+\.[^@\s]+$", s))

    # ----------------------------
    # Input Fields 
    # ----------------------------

    group_title_tf = ft.TextField(
        hint_text="Create Group",
        bgcolor=TEXTFIELD,
        border_radius=10,
        border_color="transparent",
        height=52,
        text_size=14,
        content_padding=ft.padding.symmetric(horizontal=14, vertical=12),
        expand=True,
    )
    email_tf = ft.TextField(
        hint_text="Add member email (e.g. sonja@mail.com)",
        bgcolor=TEXTFIELD,
        border_radius=10,
        border_color="transparent",
        height=46,
        text_size=13,
        content_padding=ft.padding.symmetric(horizontal=14, vertical=10),
        expand=True,
    )
    members_wrap = ft.Row(
    spacing=8,
    wrap=True
)
    info_text = ft.Text("", size=12, color=DARK)

    # ----------------------------
    # Member Management Logic
    # ----------------------------

    def rebuild_members():
        members_wrap.controls.clear()
        for em in group_members:
            def make_remove_handler(email_value: str):
                def _remove(_):
                    if email_value in group_members:
                        group_members.remove(email_value)
                        rebuild_members()
                        page.update()
                return _remove
            chip = ft.Container(
                bgcolor="#FFFFFF",
                border_radius=999,
                padding=ft.padding.symmetric(horizontal=10, vertical=6),
                border=ft.border.all(1, "#D9F5F2"),
                content=ft.Row(
                    spacing=6,
                    tight=True,
                    controls=[
                        ft.Text(em, size=12, color=DARK),
                        ft.IconButton(
                            icon=ft.Icons.CLOSE,
                            icon_size=14,
                            tooltip="Remove",
                            on_click=make_remove_handler(em),
                            style=ft.ButtonStyle(padding=ft.padding.all(0)),
                        ),
                    ],
                ),
            )
            members_wrap.controls.append(chip)

    def add_member(_=None):
        raw = (email_tf.value or "").strip().lower()
        if not raw:
            info_text.value = "Please enter an email."
            page.update()
            return
        if not is_valid_email(raw):
            info_text.value = "That doesn't look like a valid email."
            page.update()
            return
        if raw in group_members:
            info_text.value = "Member already added."
            page.update()
            return
        group_members.append(raw)
        email_tf.value = ""
        info_text.value = ""
        rebuild_members()
        page.update()

    # ----------------------------
    # Add additional member fields
    # ----------------------------

    email_tf.on_submit = add_member
    type_buttons_row = ft.Column(spacing=14)
    def type_button(label: str):
        is_active = selected_type["value"] == label
        return ft.Container(
            height=56,
            bgcolor="#FFFFFF" if is_active else CARD,
            border_radius=14,
            alignment=ft.alignment.center,
            border=ft.border.all(2, DARK if is_active else "#CDEDEA"),
            content=ft.Text(
                label,
                size=16,
                color=DARK,
                weight=ft.FontWeight.W_600 if is_active else ft.FontWeight.W_500,
            ),
            on_click=lambda e: select_type(label),
        )
    
    # ----------------------------
    # Group Type Selection
    # ----------------------------   

    def select_type(label: str):
        selected_type["value"] = label
        rebuild_type_grid()
        page.update()

    def rebuild_type_grid():
        w = content_width()
        cell_w = (w - 14) / 2
        grid = ft.Column(
            spacing=14,
            controls=[
                ft.Row(
                    spacing=14,
                    controls=[
                        ft.Container(width=cell_w, content=type_button("Trips")),
                        ft.Container(width=cell_w, content=type_button("Private")),
                    ],
                ),
                ft.Row(
                    spacing=14,
                    controls=[
                        ft.Container(width=cell_w, content=type_button("Connections")),
                        ft.Container(width=cell_w, content=type_button("Other")),
                    ],
                ),
            ],
        )
        type_buttons_row.controls = [grid]

    rebuild_type_grid()
    icon_choices = [
        ft.Icons.BEACH_ACCESS,
        ft.Icons.HOME,
        ft.Icons.GROUP,
        ft.Icons.CELEBRATION,
    ]

    def icon_circle(ix: int, icon_name):
        active = selected_icon["value"] == ix
        return ft.Container(
            width=56,
            height=56,
            border_radius=999,
            bgcolor="#FFFFFF",
            border=ft.border.all(2, DARK if active else "#CDEDEA"),
            alignment=ft.alignment.center,
            on_click=lambda e: select_icon(ix),
            content=ft.Icon(icon_name, size=26, color=DARK),
        )
    # ----------------------------
    # Icon Selection
    # ----------------------------

    def select_icon(ix: int):
        selected_icon["value"] = ix
        rebuild_icons()
        page.update()
    icons_row = ft.Row(spacing=14, alignment=ft.MainAxisAlignment.CENTER)
    def rebuild_icons():
        icons_row.controls = [icon_circle(i, ic) for i, ic in enumerate(icon_choices)]

    rebuild_icons()

    # ----------------------------
    # DONE CLICK HANDLER
    # ----------------------------
    
    def done_click(_):
        title = (group_title_tf.value or "").strip()
        if not title:
            info_text.value = "Please enter a group name."
            page.update()
            return
        if len(group_members) < 1:
            info_text.value = "Please add at least 1 member email."
            page.update()
            return
        info_text.value = ""
        page.update()

        result = create_new_group(page=page, 
                         title=title, 
                         group_members=group_members
                         )
        
        if result:
            go_group_expense()
        else:
            info_text.value = "Failed ot create group."
            page.update()

    # ----------------------------
    # Header Layout
    # ----------------------------

    header = ft.Container(
        bgcolor=SEA,
        padding=ft.padding.only(left=18, right=18, top=18, bottom=24),
        border_radius=ft.border_radius.only(bottom_left=90, bottom_right=90),
        content=ft.Column(
            spacing=14,
            controls=[
                ft.Row(
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    controls=[
                        ft.TextButton(
                            "Back",
                            on_click=go_back,
                            style=ft.ButtonStyle(color="#000000"),
                        ),
                        ft.Text(
                            "create group",
                            size=26,
                            color="white",
                            weight=ft.FontWeight.W_700,
                        ),
                        ft.TextButton(
                            "Done",
                            on_click=done_click,
                            style=ft.ButtonStyle(color="#000000"),
                        ),
                    ],
                ),
                ft.Container(
                    bgcolor=CARD,
                    border_radius=14,
                    padding=ft.padding.symmetric(horizontal=14, vertical=14),
                    content=ft.Row(
                        spacing=12,
                        controls=[
                            ft.Container(
                                width=54,
                                height=54,
                                border_radius=12,
                                bgcolor="#FFFFFF",
                                alignment=ft.alignment.center,
                                content=ft.Icon(ft.Icons.CREATE, size=30, color=DARK),
                            ),
                            group_title_tf,
                        ],
                    ),
                ),
                ft.Column(
                    spacing=10,
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Text("Choose an icon", size=13, color="white"),
                        icons_row,
                    ],
                ),
            ],
        ),
    )

    # ----------------------------
    # Body Layout
    # ----------------------------

    body = ft.Container(
        alignment=ft.alignment.top_center,
        padding=ft.padding.only(top=16, left=20, right=20, bottom=20),
        content=ft.Container(
            width=content_width(),
            content=ft.Column(
                spacing=16,
                controls=[
                    ft.Text("Type", size=14, color=DARK, weight=ft.FontWeight.W_600),
                    type_buttons_row,

                    ft.Divider(height=16, color="transparent"),

                    ft.Text("Members", size=14, color=DARK, weight=ft.FontWeight.W_600),
                    ft.Row(
                        spacing=10,
                        controls=[
                            email_tf,
                            ft.Container(
                                width=110,
                                height=46,
                                border_radius=12,
                                bgcolor=DARK,
                                alignment=ft.alignment.center,
                                on_click=add_member,
                                content=ft.Text(
                                    "Add",
                                    color="white",
                                    weight=ft.FontWeight.W_700,
                                ),
                            ),
                        ],
                    ),
                    info_text,
                    members_wrap,

                
                ],
            ),
        ),
    )
    rebuild_members()

    return ft.View(
        route="/create_group",
        bgcolor=BG,
        controls=[
            header,
            body,
        ],
        scroll=ft.ScrollMode.AUTO,
    )

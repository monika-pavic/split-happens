import flet as ft
from user_controls.editable_field import EditableField
from controller.group_service import get_group_members

SEA = "#3BBDB3"
DARK = "#004647"
BG = "#EAFFFD"
TEXTFIELD = "#ECECEC"


def GroupView(page: ft.Page):

   
    group_id = page.session.get("group_id")
    group_name = page.session.get("groupname") or f"Group {group_id}"
    group_members = get_group_members(page, group_id) or []




    def go_groupExpense(e):
        page.go("/groupExpense")


# updating groupname is not connected to backend - optional feature:

    def update_groupname_db(new_val):
        page.session.set("groupname", new_val)

    groupname_field = EditableField(
        "Groupname",
        group_name,
        DARK,
        update_groupname_db,
    )

    members_key = f"group_members_{group_id}"  # not used!!!

    members_container_ref = ft.Ref[ft.Container]()
    members_list_ref = ft.Ref[ft.Column]()
    show_btn_ref = ft.Ref[ft.ElevatedButton]()
    email_container_ref = ft.Ref[ft.Container]()
    email_tf_ref = ft.Ref[ft.TextField]()

    def refresh_members():
        if members_list_ref.current:
            members_list_ref.current.controls = [
            ft.Text(member.user.email, size=12, color=DARK)
            for member in group_members
        ]
    page.update()

    def toggle_members(e):
        members_container_ref.current.visible = not members_container_ref.current.visible
        show_btn_ref.current.text = (
            "Hide groupmembers"
            if members_container_ref.current.visible
            else "Show groupmembers"
        )
        page.update()

    # -------------------
    # adding members is not connected to backend - optional feature !!!!
    # -------------------

    def toggle_add_email(e):
        email_container_ref.current.visible = not email_container_ref.current.visible
        page.update()

    def add_email_to_members(e=None):
        email = (email_tf_ref.current.value or "").strip()
        if not email:
            return
        current = page.session.get(members_key) or []
        current.append(email)
        page.session.set(members_key, current)
        refresh_members()
        email_tf_ref.current.value = ""
        page.update()

    members_under_title = ft.Container(
        ref=members_container_ref,
        visible=False,
        margin=ft.margin.only(top=8),
        content=ft.Column(
            ref=members_list_ref,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        ),
    )

    refresh_members()

    header = ft.Container(
        bgcolor=SEA,
        padding=ft.padding.only(top=50, bottom=40),
        border_radius=ft.border_radius.only(bottom_left=90, bottom_right=90),
        content=ft.Stack(
            controls=[
                ft.IconButton(
                    icon=ft.Icons.ARROW_BACK,
                    icon_color="white",
                    on_click=go_groupExpense,
                    left=10,
                    top=0,
                ),
                ft.Row(
                    alignment=ft.MainAxisAlignment.CENTER,
                    controls=[
                        ft.Column(
                            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                            spacing=10,
                            controls=[
                                ft.Text("SPLIT HAPPENS", color="white", size=28),
                                ft.IconButton(
                                    icon=ft.Icons.PUBLIC,
                                    icon_size=80,
                                    bgcolor="white",
                                    style=ft.ButtonStyle(color={"": DARK}),
                                ),
                                groupname_field,
                                members_under_title,
                            ],
                        )
                    ],
                ),
            ],
        ),
    )

    email_field_with_check = ft.Container(
        ref=email_container_ref,
        visible=False,
        content=ft.Row(
            alignment=ft.MainAxisAlignment.CENTER,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=12,
            controls=[
                ft.Container(width=44, height=44),
                ft.TextField(
                    ref=email_tf_ref,
                    hint_text="email@example.com",
                    bgcolor=TEXTFIELD,
                    border_color="transparent",
                    height=44,
                    width=250,
                    keyboard_type=ft.KeyboardType.EMAIL,
                    on_submit=add_email_to_members,
                    content_padding=ft.padding.symmetric(horizontal=12, vertical=10),
                ),
                ft.Container(
                    width=44,
                    height=44,
                    border_radius=999,
                    alignment=ft.alignment.center,
                    bgcolor="white",
                    border=ft.border.all(1, ft.Colors.BLACK12),
                    content=ft.Icon(ft.Icons.CHECK, color=DARK, size=22),
                    on_click=add_email_to_members,
                ),
            ],
        ),
    )

    box = ft.Container(
        bgcolor="white",
        padding=20,
        width=520,
        border_radius=20,
        shadow=ft.BoxShadow(blur_radius=10, color=ft.Colors.BLACK12),
        content=ft.Column(
            spacing=15,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.ElevatedButton(
                    "Change Groupname",
                    width=250,
                    color=DARK,
                    on_click=groupname_field.edit,
                ),
                ft.ElevatedButton(
                    ref=show_btn_ref,
                    text="Show groupmembers",
                    width=250,
                    color=DARK,
                    on_click=toggle_members,
                ),
                ft.ElevatedButton(
                    "Add groupmember",
                    width=250,
                    color=DARK,
                    tooltip="Feature coming soon",
                    # add group members is not impleneted yet!
                    # on_click=toggle_add_email,
                ),
                email_field_with_check,
            ],
        ),
    )

    return ft.View(
        route="/group",
        bgcolor=BG,
        padding=0,
        controls=[
            ft.Column(
                scroll=ft.ScrollMode.AUTO,
                controls=[
                    header,
                    ft.Container(height=30),
                    ft.Row(alignment=ft.MainAxisAlignment.CENTER, controls=[box]),
                ],
            )
        ],
    )

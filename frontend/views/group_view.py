import flet as ft
from user_controls.editable_field import EditableField

SEA = "#3BBDB3"
DARK = "#004647"
BG = "#EAFFFD"

def GroupView(page: ft.Page):

    def update_groupname_db(new_val):
        page.session.set("groupname", new_val)
        print(f"Groupname updated to: {new_val}")

    
    def go_groupExpense(e): 
        page.update()
        page.go("/groupExpense")

    groupname_field = EditableField(
        "Groupname",
        page.session.get("groupname"),
        DARK,
        update_groupname_db
)


    header = ft.Container(
        bgcolor=SEA,
        padding=ft.padding.only(top=50, bottom=50),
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
                            ft.Text("SPLIT HAPPENS", color="white", size=28, weight=ft.FontWeight.W_500),
                            ft.IconButton(
                                icon=ft.Icons.PUBLIC,
                                icon_size=80,
                                bgcolor="white",
                                style=ft.ButtonStyle(color={"": DARK}),
                            ),
                            groupname_field,
                        ],
                    ),
                ],
            ),
        ],
    ),
)

    box = ft.Container(
        alignment=ft.alignment.center,
        bgcolor="white",
        padding=20,
        margin=ft.margin.symmetric(horizontal=40),
        border_radius=20,
        shadow=ft.BoxShadow(blur_radius=10, color=ft.Colors.BLACK12),
        content=ft.Column(
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            tight=True,
            spacing=15,
            controls=[
                ft.ElevatedButton("Change Groupname", color=DARK, width=250, on_click=groupname_field.edit),
                ft.ElevatedButton("Change E-Mail", color=DARK, width=250),
                ft.ElevatedButton("Change Password", color=DARK, width=250),
            ],
        ),
    )

    content = ft.Column(
        scroll=ft.ScrollMode.AUTO,
        controls=[
            header,
            ft.Container(height=20),
            box,
        ]
    )

    return ft.View(
        route="/group",
        bgcolor=BG,
        padding=0,
        controls=[content],
    )
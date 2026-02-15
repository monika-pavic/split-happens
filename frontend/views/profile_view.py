import flet as ft
from user_controls.editable_field import EditableField
from controller.user_service import get_current_user

SEA = "#3BBDB3"
DARK = "#004647"
BG = "#EAFFFD"

def ProfileView(page: ft.Page):

    user = get_current_user(page)

    #important note: updating name and user is not connected to backend!!

    def update_name_db(new_val):
        page.session.set("username", new_val)
        print(f"Username updated to: {new_val}")

    def update_email_db(new_val):
        page.session.set("email", new_val)
        print(f"Email updated to: {new_val}")

    
    def go_home(e): 
        page.update()
        page.go("/home")

    def log_out(e):
        page.session.remove("refresh_token")
        page.update()
        page.go("/start")

    username= page.session.get("username")

    name_field = EditableField(
        "Username",
        username,
        DARK,
        update_name_db
)

    email_field = EditableField(
        "Email",
        user.email,
        DARK,
        update_email_db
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
                on_click=go_home,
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
                                icon=ft.Icons.ACCOUNT_CIRCLE,
                                icon_size=80,
                                bgcolor="white",
                                style=ft.ButtonStyle(color={"": DARK}),
                            ),
                            name_field,
                            email_field,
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
                ft.ElevatedButton("Change Username", color=DARK, width=250, on_click=name_field.edit),
                ft.ElevatedButton("Change E-Mail", color=DARK, width=250, on_click=email_field.edit),
                ft.ElevatedButton("Change Password", color=DARK, width=250),
                ft.ElevatedButton("Log out", color=DARK, width=250, on_click=log_out),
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
        route="/profile",
        bgcolor=BG,
        padding=0,
        controls=[content],
    )
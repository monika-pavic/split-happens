import flet as ft

def CreateGroupView(page:ft.Page):

    # to-do: Implement me, this is just for Testing Purposes 

    def go_home(e):
        page.go("/home")

    return ft.View(
        route="/create_group",
        bgcolor="#EAFFFD",
        controls=[ft.FilledButton(text="Back", on_click=go_home, bgcolor="#3BBDB3"),
                  ft.Text("Nothing to see here yet :)")]
    )


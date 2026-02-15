import flet as ft

DARK = "#004647"
SEA = "#3BBDB3"
BG = "#EAFFFD"


def dual_floating_buttons(go_settleUp1, go_addExpense):
    return ft.Container(
        bottom=20,
        right=20,
        content=ft.Row(
            spacing=12,
            controls=[
                ft.FloatingActionButton(
                    icon=ft.Icons.ATTACH_MONEY,
                    bgcolor=DARK,
                    shape=ft.StadiumBorder(),
                    tooltip="Money",
                    on_click=go_settleUp1,
                ),
                ft.FloatingActionButton(
                    icon=ft.Icons.ADD,
                    bgcolor=DARK,
                    shape=ft.StadiumBorder(),
                    tooltip="Add new expense",
                    on_click=go_addExpense,
                ),
            ],
        ),
    ),

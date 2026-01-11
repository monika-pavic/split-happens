import flet as ft

#doesnt work
class OwnColors:
    dark_sea= "#004647",
    sandstone= "#F4CC70",
    burnt_orange= "#DE7A22",
    sea= "#3BBDB3",
    background= "#EAFFFD"


#doesnt work
def AppName():
    return ft.Text(
        value="SPLIT HAPPENS",
        size=25,
        weight=ft.FontWeight.BOLD,
        color=OwnColors.sea
    )

#doesnt work
def AppSlogan():
    return ft.Text(
        value="Split the bill, keep the squad!",
        size=15,
        color=OwnColors.burnt_orange,
    )

#doesnt work
def LoadingView(page: ft.Page):
    return ft.View(
        route= "/",
        controls=[AppName, AppSlogan],
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        vertical_alignment=ft.MainAxisAlignment.CENTER
    )

# old function, don't use it :)
# def ShowLogo():
#     return ft.Image(
#         src=f"ui_assets/LogoCutted.png",
#         width=200,
#         height=200,
#         fit=ft.ImageFit.CONTAIN,
# ) 
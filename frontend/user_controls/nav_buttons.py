import flet as ft


def NavButtons(page: ft.Page):

    def go_login(e):
        page.go("/login")

    def go_register(e):
        page.go("/register")

    appName = ft.Text("SPLIT HAPPENS",size=25,  weight=ft.FontWeight.BOLD, color="#004647")
    slogan = ft.Text("Split the bill, keep the squad.", color="#004647")
    login = ft.FilledButton(text="Login", on_click=go_login, bgcolor="#DE7A22")
    register = ft.FilledButton(text="Register", on_click=go_register, bgcolor= "#F4CC70")
   
    return ft.Column(
        controls=[appName, slogan, login, register],
        alignment=ft.MainAxisAlignment.CENTER,
        horizontal_alignment=ft.CrossAxisAlignment.CENTER
    )

def BackButtons(page: ft.Page):
    
    def go_start(e):
        page.go("/start")

    return ft.Column(
        controls=[ft.FilledButton(text="Back", on_click=go_start, bgcolor="#3BBDB3")]
    )

# # # only for testing purposes while creating new views
# def TestButton(page: ft.Page):

#     def go_home(e):
#         page.go("/home")

#     return ft.Column(
#         controls=[ft.FilledButton(text="Go to home", on_click=go_home, bgcolor="#DE7A22")]
#     )
# def TestButton2(page: ft.Page):

#      def go_groupExpense(e):
#         page.go("/groupExpense")
    
#      return ft.Column(
#         controls=[ft.FilledButton(text="Go to GroupExpense screen", on_click=go_groupExpense)]
#     )
# def TestButton3(page: ft.Page):

#      def go_addExpense(e):
#         page.go("/addExpense")
    
#      return ft.Column(
#         controls=[ft.FilledButton(text="Add an expense", on_click=go_addExpense)]
#     )
# def settleUpWho(page: ft.Page):

#     def go_home3(e):
#         page.go("/settleUpWho")
    
#     return ft.Column(
#         controls=[ft.FilledButton(text="Go to settle up screen", on_click=go_home3)]
#     )
 

from views.start_view import StartView
from views.login_view import LoginView
from views.register_view import RegisterView
from views.home_view import HomeView
from views.SettleUpScreen1_view import SettleUp1View
from views.profile_view import ProfileView
from views.SettleUpScreen2_view import SettleUp2View
from views.GroupExpense_view import GroupExpenseView
from views.AddExpense_view import addExpenseView
ROUTES = {
    "/start": StartView,
    "/login": LoginView,
    "/register": RegisterView,
    "/home": HomeView,
    "/settleUp1": SettleUp1View,
    "/profile": ProfileView,
    "/settleUp2": SettleUp2View,
    "/groupExpense": GroupExpenseView,
    "/addExpense": addExpenseView
}

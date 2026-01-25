from views.start_view import StartView
from views.login_view import LoginView
from views.register_view import RegisterView
from views.home_view import HomeView
from views.home2_view import Home2View
from views.SettleUpScreen1_view import SettleUp1View
from views.profile_view import ProfileView
from views.SettleUpScreen2_view import SettleUp2View
from views.GroupExpense_view import GroupExpenseView
from views.IndividualExpense_view import IndividualExpenseView
from views.CreateGroup_view import CreateGroupView
from views.SettleUpScreen3 import SettleUpWho
from views.FGrupExpense_view import FGroupExpenseView
from views.Fhome_view import FHomeView

from views.AddExpense_view import addExpenseView
ROUTES = {
    "/start": StartView,
    "/login": LoginView,
    "/register": RegisterView,
    "/home": HomeView,
    "/home2": Home2View,
    "/settleUp1": SettleUp1View,
    "/profile": ProfileView,
    "/settleUp2": SettleUp2View,
    "/groupExpense": GroupExpenseView,
    "/individualExpense": IndividualExpenseView,
    "/addExpense": addExpenseView,
    "/createGroup": CreateGroupView,
    "/settleUpWho" : SettleUpWho,
    "/fake1":FGroupExpenseView,
    "/fake2":FHomeView
}
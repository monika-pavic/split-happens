from views.start_view import StartView
from views.login_view import LoginView
from views.register_view import RegisterView
from views.home_view import HomeView
from views.SettleUpScreen1_view import SettleUp1View
#from views.profile_view import profileView

ROUTES = {
    "/start": StartView,
    "/login": LoginView,
    "/register": RegisterView,
    "/home": HomeView,
    "/home1": SettleUp1View
    #"/profile": ProfileView
}

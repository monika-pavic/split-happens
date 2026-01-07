from views.start_view import StartView
from views.login_view import LoginView
from views.register_view import RegisterView

ROUTES = {
    "/start": StartView,
    "/login": LoginView,
    "/register": RegisterView,
}

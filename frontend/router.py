import flet as ft

class Router:
    def __init__(self, page: ft.Page, routes: dict):
        self.page = page
        self.routes = routes

        self.page.on_route_change = self._route_change

    def _route_change(self, route):
        self.page.views.clear()

        view_func = self.routes.get(self.page.route)
        if view_func is None:
            return  # optional: 404

        
        self.page.views.append(view_func(self.page))
        self.page.update()

    def go(self, route: str):
        self.page.go(route)

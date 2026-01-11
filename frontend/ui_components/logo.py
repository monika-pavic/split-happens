
import flet as ft

def ShowLogo(width=200, height=200):
    return ft.Image(
        src="LogoCutted.png",
        width=width,
        height=height,
        fit=ft.ImageFit.CONTAIN,
    )

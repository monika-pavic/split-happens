import flet as ft

DARK= "#004647",
SANDSTONE= "#F4CC70",
ORANGE= "#DE7A22",
SEA= "#3BBDB3",
BG= "#EAFFFD",

class EditableField(ft.Container):
    def __init__(self, label_text, value, dark_color, on_save_callback):
        super().__init__()
        self.label_text = label_text
        self.value = value
        self.dark_color = dark_color
        self.on_save_callback = on_save_callback
        
        self.display_text = ft.Text(self.value, color="white", size=20)
        self.input_field = ft.TextField(
            value=self.value,
            visible=False,
            height=40,
            width=200,
            bgcolor="white",
            color=self.dark_color,
            text_size=16,
        )
        self.save_btn = ft.IconButton(
            icon=ft.Icons.CHECK, 
            visible=False, 
            on_click=self.save_click,
            icon_color="white"
        )

        self.content = ft.Row(
            controls=[self.display_text, self.input_field, self.save_btn],
            alignment=ft.MainAxisAlignment.CENTER,
        )

    def edit(self, e):
        self.display_text.visible = False
        self.input_field.visible = True
        self.save_btn.visible = True
        self.update()

    def save_click(self, e):
        self.value = self.input_field.value
        self.display_text.value = self.value
        self.display_text.visible = True
        self.input_field.visible = False
        self.save_btn.visible = False
        self.update()
        if self.on_save_callback:
            self.on_save_callback(self.value)
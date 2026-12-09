import flet as ft


class View:
    def __init__(self, page: ft.Page):
        self._page = page
        self._page.title = "Pubblicazioni scientifiche"
        self._page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
        self._page.theme_mode = ft.ThemeMode.LIGHT
        self._controller = None
        self._lst_result = None
        self._txtAuthorId = None

    def load_interface(self):
        self._page.controls.append(
            ft.Text("Pubblicazioni scientifiche", color="pink", size=24)
        )

        self._btnCreateGraph = ft.ElevatedButton(
            text="Crea grafo",
            on_click=self._controller.handleCreateGraph,
            bgcolor="pink",
            color="white",
            width=180,
        )
        self._txtAuthorId = ft.TextField(label="ID autore", width=170, border_color="pink")
        self._btnConnectedComponent = ft.ElevatedButton(
            text="Componente connessa",
            on_click=self._controller.handleConnectedComponent,
            bgcolor="pink",
            color="white",
            width=210,
        )
        self._page.controls.append(
            ft.Row(
                [self._btnCreateGraph, self._txtAuthorId, self._btnConnectedComponent],
                alignment=ft.MainAxisAlignment.CENTER,
                wrap=True,
            )
        )
        self._lst_result = ft.ListView(expand=1, spacing=10, padding=20, auto_scroll=False)
        self._page.controls.append(self._lst_result)
        self.update_page()

    def set_controller(self, controller):
        self._controller = controller

    def update_page(self):
        self._page.update()

    def alert(self, msg):
        self._page.open(ft.AlertDialog(title=ft.Text(msg)))
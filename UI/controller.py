import flet as ft

class Controller:
    def __init__(self, view, model):
        self._view = view
        self._model = model

    def handleCreateGraph(self, e):
        grafo = self._model.createGraph()

        self._view._lst_result.controls.clear() # Svuoto la lista.
        self._view._lst_result.controls.append(ft.Text(f"Numero di nodi: {len(grafo.nodes)}, numero di archi: {len(grafo.edges)}"))
        self._view._lst_result.controls.append(ft.Text(f"Lista delle 20 collaborazioni di peso maggiore:"))

        top_collabs = self._model.getTopCollaborations()
        for collab in top_collabs:
            self._view._lst_result.controls.append(ft.Text(f"{collab}"))

        self._view.update_page()

    def handleConnectedComponent(self, e):
        if self._model._grafo is None:
            self._view.alert(f"Devi prima creare il grafo!!!")
            return

        testo = self._view._txtAuthorId.value
        try:
            id_autore = int(testo)
        except:
            self._view.alert(f"Devi inserire un intero!!!")
            return

        if id_autore not in self._model._dizionario_autori:
            self._view.alert(f"Devi inserire un id valido!!!")
            return

        nodo_sorgente = self._model._dizionario_autori[19781]

        # Usando la funzione del model che si appoggia a NetworkX.
        albero = self._model.calcolaComponenteConnessa(nodo_sorgente)
        lista = albero.nodes

        # Usando la funzione del model che implemento in modo ricorsivo
        lista = self._model.visita_in_profondita_ricorsiva(nodo_sorgente)

        self._view._lst_result.controls.clear()  # Svuoto la lista
        self._view._lst_result.controls.append(ft.Text(f"Numero di autori nella componente connessa: {len(lista)}"))
        self._view._lst_result.controls.append(ft.Text(f"Autori:"))

        for autore in lista:
            self._view._lst_result.controls.append(ft.Text(f"{autore}"))

        self._view.update_page()
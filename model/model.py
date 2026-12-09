from string import punctuation
from networkx.algorithms import dfs_tree
from database.DAO import DAO
import networkx as nx

class Model:
    def __init__(self):
        self._lista_autori = []
        self._dizionario_autori = {}
        self._grafo = None

    # Costruzione del grafo con la query SQL più complessa per gli archi.
    # Questa query usa JOIN, GROUP BY e COUNT(*), e poi semplicemente add_edge() sugli oggetti di tipo Collaboration ottenuti dal database.
    def createGraph(self):
        if len(self._lista_autori) != 0:
            pass
        else: # Autori non ancora letti.
            self._lista_autori = DAO.read_all_authors() # Li leggo dal database.
            for a in self._lista_autori: # Dalla lista costruisco anche il dizionario.
                self._dizionario_autori[a.author_id] = a

        # Posso restituire il grafo, se l'ho già costruito.
        if self._grafo is not None:
            return self._grafo
        # Posso costruirlo se non l'ho già fatto.
        self._grafo = nx.Graph()

        # Aggiungo i nodi.
        self._grafo.add_nodes_from(self._lista_autori)

        # Aggiungo gli archi, leggendoli direttamente dal database (collaborazioni).
        collaborations = DAO.read_all_collaborations(self._dizionario_autori)
        for c in collaborations:
            self._grafo.add_edge(c.a1, c.a2, p=c.p) # Il peso è già stato estratto dalla query.

        return self._grafo

    # Resituisce 20 collaborazioni in ordine di peso decrescente.
    def getTopCollaborations(self):
        # Recupero le collaborazioni.
        # Avrei potuto usare anche gli archi del grafo per evitare di ripetere la query.
        collabs = DAO.read_all_collaborations(self._dizionario_autori)

        # Le ordino e prendo le top 20.
        sorted_collabs = sorted(collabs, key=lambda c: c.p, reverse=True)
        top_collabs = []
        for i in range(0, 20):
            top_collabs.append(sorted_collabs[i])

        return top_collabs

    # Modo alternativo di costruire il grafo con una query molto più semplice per gli archi.
    # Questa query estrae tutte le authorship (pubblicazione, autore) dal database e poi costruisce le informazioni sulle collaborazioni in Python.
    def createGraphWithSimpleSQL(self):
        if len(self._lista_autori) != 0:
            pass
        else:
            self._lista_autori = DAO.read_all_authors()
            for a in self._lista_autori:
                self._dizionario_autori[a.author_id] = a

        if self._grafo is not None:
            return self._grafo
        self._grafo = nx.Graph()

        self._grafo.add_nodes_from(self._lista_autori)

        # Aggiungo gli archi, leggendo le authorship e poi costruendo le collaborazioni in Python.
        authorships = DAO.read_all_authorships()

        # Creo il dizionario authors_by_publication, dove ogni chiave è l'id pubblicazione.
        # Per ogni pubblicazione memorizzo una lista di oggetti di tipo autore.
        authors_by_publication = {}
        for row in authorships:
            publication_id = row['publication_id']
            author_id = row['author_id']
            if publication_id not in authors_by_publication: # Se la lista di autori per quella pubblicazione non c'è ancora, la creo (vuota).
                authors_by_publication[publication_id] = []
            # Poi aggiungo l'autore a quella pubblicazione (per ogni autore).
            authors_by_publication[publication_id].append(self._dizionario_autori[author_id])  # Popolo.

        # Ora costruisco le collaborazioni.
        for coauthors in authors_by_publication.values(): # Per lista di autori associata a ciascuna pubblicazione, provo a combinare ogni autore in quella lista con ogni autore in quella lista.
            for i in range(0, len(coauthors)):
                for j in range(i + 1, len(coauthors)): # Evito di combinare lo stesso autore e lo faccio in un solo verso.
                    a1 = coauthors[i]
                    a2 = coauthors[j]
                    if self._grafo.has_edge(a1, a2): # Se c'era già un arco (collaborazione) tra quei due autori, incremento il peso.
                        self._grafo[a1][a2]['p'] += 1
                    else:
                        self._grafo.add_edge(a1, a2, p=1) # Altrimenti, la creo con peso 1.

        return self._grafo

    # Approccio per calcolare la componente connessa.
    # Uso l'implementazione della visita in profondità fornita da NetworkX, dfs_tree().
    def calcolaComponenteConnessa(self, nodo_sorgente):
        albero = nx.dfs_tree(self._grafo, nodo_sorgente)
        return albero

    # Approccio basato su una implementazione della visita in profondità.
    # Seguo lo pseudocodice mostrato, con soluzione ricorsiva.
    def visita_in_profondita_ricorsiva(self, nodo_sorgente):
        visitati = set()  # Insieme che uso per tenere traccia dei nodi già visitati.
        elenco_nodi = []  # Lista che terrà in ordine i nodi dell'albero di visita.

        # Funzione ricorsiva.
        def ricorsione(nodo):
            visitati.add(nodo)
            elenco_nodi.append(nodo)
            for vicino in self._grafo.neighbors(nodo):
                if vicino not in visitati:
                    ricorsione(vicino)

        # Faccio partire la ricorsione sul nodo sorgente.
        ricorsione(nodo_sorgente)

        return elenco_nodi
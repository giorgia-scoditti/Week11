from database.DB_connect import DBConnect
from model.author import Author
from model.collaboration import Collaboration

class DAO:
    @staticmethod
    def read_all_authors():
        conn = DBConnect.get_connection()
        cursor = conn.cursor(dictionary=True)
        query = """SELECT * FROM authors""" # ORDER BY author_id
        cursor.execute(query)
        result = []
        for row in cursor:
            a = Author(**row) # Author(row["author_id"], row["name"])
            result.append(a)
        return result

    @staticmethod
    def read_all_collaborations(dizionario_autori):
        conn = DBConnect.get_connection()
        cursor = conn.cursor(dictionary=True)
        query = """SELECT a1.author_id AS id1, a2.author_id AS id2, count(*) AS p
                    FROM authorship a1, authorship a2
                    WHERE a1.publication_id = a2.publication_id 
                    AND a1.author_id < a2.author_id
                    GROUP BY a1.author_id, a2.author_id
                """
        cursor.execute(query)
        result = []
        for row in cursor:
            autore1 = dizionario_autori[row["id1"]]
            autore2 = dizionario_autori[row["id2"]]
            c = Collaboration(autore1, autore2, row["p"])
            result.append(c)
        return result

    @staticmethod
    def read_all_authorships():
        conn = DBConnect.get_connection()
        cursor = conn.cursor(dictionary=True)
        query = """SELECT publication_id, author_id FROM authorship"""
        cursor.execute(query)
        result = []
        for row in cursor:
            result.append(row)
        return result
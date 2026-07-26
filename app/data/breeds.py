from app.data.db import get_db_conn

def tuple_to_breedname(tup):
    id, breedname = tup
    return {
        "id": id,
        "name": breedname
    }

def get_breeds():
    conn = get_db_conn()
    if conn:
        query = "SELECT * FROM Breeds"
        cursor = conn.cursor()

        cursor.execute(query)
        breeds = cursor.fetchall()

        cursor.close()
        conn.close()

        return [tuple_to_breedname(row) for row in breeds]

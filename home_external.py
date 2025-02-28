import psycopg2
from urllib.parse import urlparse
url = urlparse("postgres://barayasuper:xfmF0McmlOLkeNCAkIaDvo8OHf44IpRR@dpg-cnal3nv79t8c73be4kbg-a.oregon-postgres.render.com/dbvoto_0r1v")

try:
    # Establecer la conexión con la base de datos de Postgres
    conn = psycopg2.connect(
        database=url.path[1:],
        user=url.username,
        password=url.password,
        host=url.hostname,
        port=url.port

    )
    # Comprobar que la conexión se realizó con éxito
    cursor = conn.cursor()
    cursor.execute("SELECT version();")
    record = cursor.fetchone()
    print("Conexión exitosa a la base de datos de Postgres:", record[0])
except (Exception, psycopg2.Error) as error:
    print("Error al conectar a la base de datos de Postgres:", error)
    conn = None
finally:
    # Cerrar la conexión con la base de datos
    if conn:
        cursor.close()
        conn.close()
        print("Conexión cerrada.")


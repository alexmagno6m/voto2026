import psycopg2

try:
    # Establecer la conexión con la base de datos de Postgres
    conn = psycopg2.connect(
        database="dbvoto",
        user="barayasuper",
        password="NocciO80",
        host="127.0.0.1",
        port="5432"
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

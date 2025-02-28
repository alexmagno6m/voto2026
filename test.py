import psycopg2
from tkinter import *

root = Tk()
test = StringVar()
message = Label(root)
# establacer conexion
def check_fun():
    global message
    conn = psycopg2.connect(
            database="dbvoto",
            user="barayasuper",
            password="NocciO80",
            host="127.0.0.1",
            port="5432"
        )

    # abrir cursor para realizar consultas
    cur = conn.cursor()

    # variable con el texto a buscar


    # consulta SQL para buscar en la tabla "votes"
    sql = "SELECT * FROM passwords WHERE upassword = %s"

    # ejecutar la consulta y pasar la variable de texto como parametro
    cur.execute(sql, (e1.get(),))

    # obtener los resultados de la consulta
    result = cur.fetchone()

    # si el resultado es None, no se encontró la cadena de texto en la tabla
    if result is None:
        message = Label(text="La cadena de texto no se encuentra en la tabla")
    else:
        message = Label(text="La cadena de texto se encuentra en la tabla")
    message.pack()

    # cerrar cursor y conexion
    cur.close()
    conn.close()

root.minsize(150, 150)
e1 = Entry(root, textvariable=test)
e1.pack()

b1 = Button(root, text='check', command=check_fun)
b1.pack()

l1 = Label(root, textvariable=message)


root.mainloop()
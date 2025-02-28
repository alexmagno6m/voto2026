from ttkbootstrap import *
import psycopg2
color1 = "#2A324B"
root = Window(themename="solar")
root.minsize(300,600)
total = StringVar()

font = ("Arial", 14)



# Definición del id de la fila que queremos recuperar
def resultados():
    conn = psycopg2.connect(
        database="dbvoto",
        user="barayasuper",
        password="NocciO80",
        host="127.0.0.1",
        port="5432"
    )

    cur = conn.cursor()
    cur2 = conn.cursor()
    cur2.execute("SELECT SUM(votes_p) FROM votes")
    resultado = cur2.fetchone()[0]
    for id in range(1, 17):
        query = "SELECT * FROM votes WHERE candidate_id = %s"
        cur.execute(query, (id,))
        fila = cur.fetchone()
        print(fila[1])

        eti = Label(root, text="{} {}".format(fila[1],fila[2]), font=font)
        eti.grid(column=0, row=id)
    total.set("Votos Totales {}".format(resultado))
    etitotal = Label(root, textvariable=total, font=font)
    etitotal.grid(column=0, row=17)
    print("votos totales", resultado)

    cur.close()
    conn.close()

boton = Button(root, text="Resultados", command=resultados)
boton.grid(column=0, row=0)
root.mainloop()
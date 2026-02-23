from ttkbootstrap import *
import psycopg2
import datetime
from urllib.parse import urlparse
from cryptography.fernet import Fernet

key = input("Ingrese clave maestra: ").encode()
cipher = Fernet(key)

with open("config.enc", "rb") as f:
    encrypted = f.read()

decrypted = cipher.decrypt(encrypted).decode()



url = urlparse(decrypted)

color1 = "#2A324B"
root = Window(themename="darkly")
root.geometry('300x600')
total = StringVar()
infofinal = StringVar()

font = ("Arial", 14)

progress = Progressbar(root, length=220, maximum=100, bootstyle="success")
progress.grid(column=0, row=0, pady=10, padx=10)

# Definición del id de la fila que queremos recuperar
def resultados():
    progress.step(20)
    progress.update()
    conn = psycopg2.connect(
        database=url.path[1:],
        user=url.username,
        password=url.password,
        host=url.hostname,
        port=url.port
    )

    cur = conn.cursor()
    cur2 = conn.cursor()
    cur2.execute("SELECT SUM(votes_p) FROM votes")
    resultado = cur2.fetchone()[0]
    progress.step(20)
    progress.update()
    for id in range(1, 15):
        query = "SELECT * FROM votes WHERE candidate = %s"
        cur.execute(query, (id,))
        fila = cur.fetchone()
        print(fila[1])

        eti = Label(root, text="{} {}".format(fila[1],fila[2]), font=font)
        eti.grid(column=0, row=id+1)
        eti.update()
        progress.step(3)
 #       if id == 10:
  ##         progress.update()


    total.set("Votos Totales {}".format(resultado))
    etitotal = Label(root, textvariable=total, font=font, bootstyle='inverse-success')
    etitotal.grid(column=0, row=18)
    print("votos totales", resultado)

    cur.close()
    conn.close()
    progress.step(18)
    progress.update()
    hora_actual = datetime.datetime.now().strftime("%H:%M:%S")
    infofinal.set(f' Boletín expedido a las {hora_actual}')
    info = Label(root, textvariable=infofinal, bootstyle='warning')
    info.grid(column=0, row=19)


boton = Button(root, text="Resultados", command=resultados)
boton.grid(column=0, row=1, padx=10)


root.mainloop()
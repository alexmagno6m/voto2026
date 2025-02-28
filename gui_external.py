from ttkbootstrap import *
import datetime
from PIL import ImageTk, Image
import psycopg2
from urllib.parse import urlparse

url = urlparse(
    "postgresql://barayasuper:6ADOON4PAaFals7RxwzXlfZ2lI9e5eYB@dpg-cuvvi55umphs73cetgq0-a.oregon-postgres.render.com/voto2025")

root = Window(themename="darkly")

hour = StringVar()
password = StringVar()
query = StringVar()
total = StringVar()

# personeros
img1 = Image.open("img/P01.jpg")
image1 = ImageTk.PhotoImage(img1)
img2 = Image.open("img/P02.jpg")
image2 = ImageTk.PhotoImage(img2)
img3 = Image.open("img/P03.jpg")
image3 = ImageTk.PhotoImage(img3)
img4 = Image.open("img/P04.jpg")
image4 = ImageTk.PhotoImage(img4)
img5 = Image.open("img/P05.jpg")
image5 = ImageTk.PhotoImage(img5)

# contralores
img1 = Image.open("img/C01.jpg")
image1_c = ImageTk.PhotoImage(img1)
img2 = Image.open("img/C02.jpg")
image2_c = ImageTk.PhotoImage(img2)
img3 = Image.open("img/C03.jpg")
image3_c = ImageTk.PhotoImage(img3)
img4 = Image.open("img/C04.jpg")
image4_c = ImageTk.PhotoImage(img4)
img5 = Image.open("img/C05.jpg")
image5_c = ImageTk.PhotoImage(img5)
img6 = Image.open("img/C06.jpg")
image6_c = ImageTk.PhotoImage(img6)


def check(event=None):
    progress.step(10)
    progress.update()
    conn = psycopg2.connect(
        database=url.path[1:],
        user=url.username,
        password=url.password,
        host=url.hostname,
        port=url.port
    )
    progress.step(25)
    progress.update()
    cur = conn.cursor()
    sql = "SELECT * FROM passwords WHERE upassword = %s"
    cur.execute(sql, (password.get(),))
    result = cur.fetchone()
    sql2 = "SELECT * FROM checked WHERE upassword = %s"
    cur2 = conn.cursor()
    cur3 = conn.cursor()
    cur2.execute(sql2, (password.get(),))
    result2 = cur2.fetchone()
    if result is None:
        query.set("CLAVE INCORRECTA")
        password.set('')
        progress.step(65)
        progress.update()

    else:
        if result and result2 is None:
            query.set("USUARIO LISTO PARA VOTAR")
            sql3 = "INSERT INTO checked (upassword) VALUES (%s)"
            cur3.execute(sql3, (password.get(),))
            enabled_p()
            progress.step(20)
            progress.update()
            entry_check.config(state="disabled")
        else:
            query.set("CLAVE CORRECTA PERO EL USUARIO YA VOTO EN EL SISTEMA AVISE AL DOCENTE")
            progress.step(65)
            progress.update()
            password.set('')
    conn.commit()
    cur.close()
    cur2.close()
    cur3.close()
    conn.close()
    print('listo')


def vote_input(candidate_id):
    progress.step(5)
    progress.update()
    conn = psycopg2.connect(
        database=url.path[1:],
        user=url.username,
        password=url.password,
        host=url.hostname,
        port=url.port
    )
    cur = conn.cursor()
    sql = f"UPDATE votes SET votes_p = votes_p + 1 WHERE candidate = {candidate_id};"
    cur.execute(sql)
    conn.commit()
    cur.close()
    conn.close()
    enabled_co()
    disabled_p()
    progress.step(15)
    progress.update()


def vote_input_co(candidate_id):
    progress.step(15)
    progress.update()
    conn = psycopg2.connect(
        database=url.path[1:],
        user=url.username,
        password=url.password,
        host=url.hostname,
        port=url.port
    )
    cur = conn.cursor()
    sql = f"UPDATE votes SET votes_p = votes_p + 1 WHERE candidate = {candidate_id};"
    cur.execute(sql)
    cur2 = conn.cursor()
    cur2.execute("SELECT SUM(votes_p) FROM votes")
    totales = cur2.fetchone()[0]
    hora_actual = datetime.datetime.now().strftime("%H:%M:%S")
    total.set('Votos totales {}, calculados en este terminal a las {}'.format(totales, hora_actual))
    conn.commit()
    cur.close()
    cur2.close()
    conn.close()
    disabled_co()
    progress.step(10)
    progress.update()
    password.set('')
    entry_check.config(state='active')
    query.set("VOTO REGISTRADO!, SIGUIENTE USUARIO")
    entry_check.focus()


def enabled_p():
    for child in frame_photo_p.winfo_children():
        child.config(state='active')
    button_b_c.config(state='active')
    hour.set(datetime.datetime.now().strftime("%H:%M:%S"))


def enabled_co():
    for child in frame_photo_co.winfo_children():
        child.config(state='active')
    button_b_co.config(state='active')


def disabled_p():
    for child in frame_photo_p.winfo_children():
        child.config(state='disabled')
    button_b_c.config(state='disabled')


def disabled_co():
    for child in frame_photo_co.winfo_children():
        child.config(state='disabled')
    button_b_co.config(state='disabled')
    password.set('')
    query.set('Voto registrado')


root.title('Elección Gobierno Escolar Colegio Antonio Baraya IED')
root.geometry("1920x1100")

frame_title = Frame(root)
frame_title.pack(fill=X, padx=10, pady=5)
label_title = Label(frame_title, text="Elección Gobierno Escolar 2025",
                    font=("Arial", 24, "bold"),
                    bootstyle="default")
label_title.pack(side="left")

frame0 = LabelFrame(root, text="Check Credentials", bootstyle="success")
frame0.pack(fill=X, padx=10, pady=5)
frame_check = Frame(frame0)
frame_check.pack()
label_check = Label(frame_check, text="Ingrese password válido")
label_check.grid(column=0, row=0)
entry_check = Entry(frame_check, justify=CENTER,
                    textvariable=password)
entry_check.focus()
entry_check.bind('<Return>', check)
entry_check.grid(column=1, row=0)
label_query = Label(frame_check, textvariable=query)
label_query.grid(column=0, row=1, columnspan=2)
progress = Progressbar(frame_check, length=160, bootstyle="success", maximum=100)
progress.grid(columnspan=2, row=2, pady=5)

frame1 = LabelFrame(root, text="Voto de Personero (Selection of Representative Vote)",
                    bootstyle="default")
frame1.pack(fill=X, padx=10, pady=5)
frame_names_p = Frame(frame1)
frame_names_p.pack()

candidates_p = ["01 - Sara Acosta",
                "02 - Daniel Amaya",
                "03 - Emmanuel Guevara",
                "04 - Juan Avendaño",
                "05 - Johan Firacative"
                ]

for item in candidates_p:
    Label1 = Label(frame_names_p, text=item)
    Label1.grid(column=candidates_p.index(item), row=0, padx=70, pady=5, sticky="nsew")
    frame1.columnconfigure(candidates_p.index(item), weight=1)

frame_photo_p = Frame(frame1)
frame_photo_p.pack()

button_1 = Button(frame_photo_p, image=image1, command=lambda: vote_input(1))
button_1.grid(column=0, row=0, padx=5, pady=5, sticky="nsew")
button_2 = Button(frame_photo_p, image=image2, command=lambda: vote_input(2))
button_2.grid(column=1, row=0, padx=5, pady=5, sticky="nsew")
button_3 = Button(frame_photo_p, image=image3, command=lambda: vote_input(3))
button_3.grid(column=2, row=0, padx=5, pady=5, sticky="nsew")
button_4 = Button(frame_photo_p, image=image4, command=lambda: vote_input(4))
button_4.grid(column=3, row=0, padx=5, pady=5, sticky="nsew")
button_5 = Button(frame_photo_p, image=image5, command=lambda: vote_input(5))
button_5.grid(column=4, row=0, padx=5, pady=5, sticky="nsew")

for i in range(5):
    frame_photo_p.columnconfigure(i, weight=1)

for child in frame_photo_p.winfo_children():
    child.config(state='disabled')

frame_blanco_p = Frame(frame1)
frame_blanco_p.pack(fill=X)
button_b_c = Button(frame_blanco_p, text="VOTO EN BLANCO PERSONERO",
                    command=lambda: vote_input(6), bootstyle='info')
button_b_c.config(state='disabled')
button_b_c.pack(pady=5)

frame3 = LabelFrame(root, text="Voto de Contralor (Selection of Comptroller)",
                    bootstyle="default")
frame3.pack(fill=X, padx=10, pady=5)
frame_names_c = Frame(frame3)
frame_names_c.pack()

candidates_c = ["01 - Valentina López",
                "02 - Laura Grajales",
                "03 - Johan Melo",
                "04 - Valentina Bedoya",
                "05 - Nathalia Vargas",
                "06 - Ronald Rojas"]

for item in candidates_c:
    Label3 = Label(frame_names_c, text=item)
    Label3.grid(column=candidates_c.index(item), row=0, padx=85, pady=5, sticky="nsew")
    frame3.columnconfigure(candidates_c.index(item), weight=1)

frame_photo_co = Frame(frame3)
frame_photo_co.pack()

button_1 = Button(frame_photo_co, image=image1_c, command=lambda: vote_input_co(7))
button_1.grid(column=0, row=0, padx=10, pady=5, sticky="nsew")
button_2 = Button(frame_photo_co, image=image2_c, command=lambda: vote_input_co(8))
button_2.grid(column=1, row=0, padx=10, pady=5, sticky="nsew")
button_3 = Button(frame_photo_co, image=image3_c, command=lambda: vote_input_co(9))
button_3.grid(column=2, row=0, padx=10, pady=5, sticky="nsew")
button_4 = Button(frame_photo_co, image=image4_c, command=lambda: vote_input_co(10))
button_4.grid(column=3, row=0, padx=10, pady=5, sticky="nsew")
button_5 = Button(frame_photo_co, image=image5_c, command=lambda: vote_input_co(11))
button_5.grid(column=4, row=0, padx=10, pady=5, sticky="nsew")
button_6 = Button(frame_photo_co, image=image6_c, command=lambda: vote_input_co(12))
button_6.grid(column=5, row=0, padx=10, pady=5, sticky="nsew")

for i in range(5):
    frame_photo_co.columnconfigure(i, weight=1)

for child in frame_photo_co.winfo_children():
    child.config(state='disabled')

frame_blanco_co = Frame(frame3)
frame_blanco_co.pack(fill=X)
button_b_co = Button(frame_blanco_co, text="VOTO EN BLANCO CONTRALOR",
                     command=lambda: vote_input_co(13), bootstyle='info')
button_b_co.config(state='disabled')
button_b_co.pack(pady=5)

labelhour = Label(root, textvariable=total)
labelhour.pack()

frame_rights = Frame(root)
frame_rights.pack(fill=X, padx=10, pady=5)
label_rights = Label(frame_rights, text="Powered by Python - Created by BitSmart | Alexander Acevedo 2016-2025")
label_rights.pack(side="right")

root.mainloop()

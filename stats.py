from PIL import Image



Image.CUBIC = Image.BICUBIC
from ttkbootstrap import *
import datetime
import psycopg2
from urllib.parse import urlparse
from cryptography.fernet import Fernet

key = input("Ingrese clave maestra: ").encode()
cipher = Fernet(key)

with open("config.enc", "rb") as f:
    encrypted = f.read()

decrypted = cipher.decrypt(encrypted).decode()


root = Window(themename='darkly')
root.geometry('1366x800')
total_votes = IntVar(value=0)
abstension_p = DoubleVar(value=100)
votos_play = DoubleVar(value=100)
users = IntVar(value=0)
hora_final = StringVar()
total = 902
checkes = 125
percentage = checkes * 100 / total
size_meter = 20
votos_esperados = 902 * 3
metesize = 230

url = urlparse(decrypted)

def check_stats():
    progress.step(25)
    progress.update()
    conn = psycopg2.connect(
        database=url.path[1:],
        user=url.username,
        password=url.password,
        host=url.hostname,
        port=url.port
    )
    cursor = conn.cursor()
    consulta = "SELECT COUNT(*) FROM checked"
    cursor.execute(consulta)
    progress.step(25)
    progress.update()
    users_checked = (cursor.fetchone()[0])
    consulta2 = "SELECT SUM(votes_p) FROM votes"
    cursor.execute(consulta2)
    progress.step(25)
    progress.update()
    total_votes = (cursor.fetchone()[0])
    abstension_p = round(((781 - users_checked) * 100 / 781), 1)
    votos_play = round(((votos_esperados - total_votes) * 100 / votos_esperados), 1)

    cursor.close()
    conn.close
    meter1.configure(amountused=total_votes)
    meter2.configure(amountused=votos_play)
    meter3.configure(amountused=users_checked)
    meter4.configure(amountused=abstension_p)
    progress.step(23)
    progress.update()
    hora_actual = datetime.datetime.now().strftime("%H:%M:%S")
    hora_final.set(f'Boletin actualizado a las {hora_actual}')
    progress.step(2)
    progress.update()


# print("total usuarios=", total_checked, "total votos=",total_votes )


# generate = Button(root, text="generate", command=check_stats)
# generate.pack()
check_button = Button(root, text="Check", command=check_stats)
check_button.pack(pady=5)

info_hour = Label(root, textvariable=hora_final)
info_hour.pack(pady=5)

progress = Progressbar(root, length=220, maximum=100, bootstyle="success")
progress.pack(pady=5)

grilla = Frame(root)
grilla.pack()

votes_stats = LabelFrame(grilla, text="Votos en el sistema")
votes_stats.grid(row=0, column=0, sticky="nsew", padx=5, pady=5)
votes_stats_p = LabelFrame(grilla, text="Votantes")
votes_stats_p.grid(row=1, column=0, sticky="nsew", padx=5, pady=5)

user_stats = LabelFrame(grilla, text="Votos en disputa restantes")
user_stats.grid(row=0, column=1, sticky="nsew", padx=5, pady=5)
user_stats_p = LabelFrame(grilla, text="Electores restantes")
user_stats_p.grid(row=1, column=1, sticky="nsew", padx=5, pady=5)

meter1 = Meter(votes_stats,
               metersize=metesize,
               padding=5,
               amountused=total_votes.get(),
               metertype="semi",
               subtext="Votos en el sistema",
               subtextfont='size 10',
               meterthickness=size_meter,
               amounttotal=votos_esperados,
               textfont='size 30',
               bootstyle="success"
               )
meter1.pack()

meter2 = Meter(user_stats,
               metersize=metesize,
               padding=5,
               amountused=votos_play.get(),
               textright='%',
               metertype="semi",
               subtext="Votos restantes posibles",
               subtextfont='size 10',
               meterthickness=size_meter,
               amounttotal=100,
               textfont='size 30',
               bootstyle="warning"
               )
meter2.pack()

meter3 = Meter(votes_stats_p,
               metersize=metesize,
               padding=5,
               amountused=users.get(),
               metertype="semi",
               subtext="Votantes",
               subtextfont='size 10',
               meterthickness=size_meter,
               amounttotal=792,
               textfont='size 30',
               bootstyle="success"
               )
meter3.pack()
meter4 = Meter(user_stats_p,
               metersize=metesize,
               padding=5,
               amountused=abstension_p.get(),
               textright='%',
               metertype="semi",
               subtext="Electores activos restantes",
               subtextfont='size 10',
               meterthickness=size_meter,
               amounttotal=100,
               textfont='size 30',
               bootstyle="warning"
               )
meter4.pack()
info = Label(root, text="Powered by: BitSmart | Alexander Acevedo Gómez")
info.pack()

root.mainloop()

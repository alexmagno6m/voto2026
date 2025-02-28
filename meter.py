from ttkbootstrap import *
root = Window(themename="solar")


meter = Meter(root,
              metersize=180,
              padding=5,
              amountused=0,
              metertype="semi",
              subtext='Votos totales',
              interactive=False)
meter.pack()
root.mainloop()
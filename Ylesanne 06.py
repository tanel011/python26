# 02.12.2026 Tanel

# Kasuta Python Turtles’i, et joonistada stseen, kus redel toetub majale 53° nurga all. Redeli ülemine ots peaks ulatuma 4,4 meetri kõrgusele maja seinal virtuaalses mõõtkavas.
# Muuda nurgad radiaanideks (radian)
# Redeli kaugus seinast: kasuta tangensfunktsiooni (tan) ja antud nurka, et leida, kui kaugele redeli alumine ots on seinast. Valem: Kaugus=Kõrgus_seinal/tan⁡(Nurk)
# Redeli pikkus: kasuta Pythagorase teoreemi, et leida redeli pikkus, kui tead redeli kõrgust seinal ja kaugust seinast. Valem: Pikkus=(Kõrgus seinal)2+(Kaugus_seinast)2
# Ümarda vastus 2 komakohta
# Kuva vastused konsoolid

import math
import turtle

tous = 15
maa = 140
nurk = math.atan(tous/maa) * (180/math.pi)
prots = int((nurk / maa)*100)
print(prots)
turtle.lt(nurk)
turtle.fd(maa*2)


turtle.done()
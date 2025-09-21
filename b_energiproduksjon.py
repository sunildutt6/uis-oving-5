#mer avansert funksjon
import math


#sirketl funksjon for areal
def arealen_til_sirkel(radien):
    areal = math.pi * (radien ** 2)
    return areal

#funksjon for effekt
def regner_effekten(strøm, tettehet= 1000, turbin_effekt= 0.3, diameter =1):
    radien = diameter / 2
    areal = arealen_til_sirkel(radien)
    effekt = 0.5 * turbin_effekt * tettehet * areal* (strøm ** 3)
    return effekt

# Vannturbin med strøm = 3 m/s
print("Vannturbin:", round(regner_effekten(3),2), "W")

#vindturbine med strøm = 3 m/s
print("Vindturbine:", round(regner_effekten(3, tettehet=1.29),2), "W" )
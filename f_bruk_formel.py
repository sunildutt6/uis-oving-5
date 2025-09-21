#Bruk formelen fra øving 3 oppgave h til å regne ut effekt produsert for hvert tidspunkt basert på total vannstrøm.
# #Lag ei liste eller numpy array med effekt på samme vis som for vannstrøm.

#mer avansert funksjon
import numpy as np
import math
import matplotlib.pyplot as plt

# a) total strøm for ett punkt
def total_stroem(r1, r2):
    return math.sqrt(r1**2 + r2**2)

# c) les filen til tre numpy-arrays
def les_tidevannsdata(filnavn="tidevannsdata_csv.txt"):
    tid, r1, r2 = [], [], []
    with open(filnavn, "r", encoding="utf-8") as f:
        next(f)  # hopp over header
        for linje in f:
            if not linje.strip():
                continue
            a, b, c = [x.strip() for x in linje.strip().split(";")]
            tid.append(float(a))
            r1.append(float(b))
            r2.append(float(c))
    return np.array(tid), np.array(r1), np.array(r2)

# f) beregn turbin-effekt
def areal_fra_diameter(diameter):
    radius = diameter / 2
    return math.pi * radius**2

def turbin_effekt(total_stroem, tetthet=1025, virkningsgrad=0.3, diameter=3):
    A = areal_fra_diameter(diameter)
    return 0.5 * virkningsgrad * tetthet * A * total_stroem**3

# --- kjøring ---
tid, r1, r2 = les_tidevannsdata("tidevannsdata_csv.txt")

# d) total vannstrøm
total = np.sqrt(r1**2 + r2**2)

# f) beregn effekt
effekt = turbin_effekt(total)
gjennomsnitt_vannstrøm = np.mean(total)
max_effekt = np.max(total)

gjennomsnitt_effekt = np.mean(effekt)

print("Total vannstrøm (første 5):", total[:5])
print("Effekt (første 5):", effekt[:5])

# h)  Regn ut og skriv ut gjennomsnittlig vannstrøm
print(f"Gjennomsnittlig vannstrøm : {gjennomsnitt_vannstrøm:.2f} W")

# i) i) Regn ut og skriv ut hvor mye effekt du får basert på denne snittstrømmen
print(f"Maksmimal effekt : {max_effekt:.2f} W")

#j)Regn ut gjennomsnittlig effekt basert på lista fra oppgave f). Skriv ut gjennomsnittlig effekt.
print(f"Gjennomsnitt effekt : {gjennomsnitt_effekt:.2f} W")

# g) Plott en kurve med tid på x-aksen og effekt generert på y-aksen med matplotlib

plt.figure(figsize=(10,5))
plt.plot(tid, effekt, color="green", label="Turbin effekt")

# Pynt på grafen
plt.xlabel("Tid [s]")
plt.ylabel("Effekt [W]")
plt.title("Effekt produsert av turbin over tid")
plt.legend()
plt.grid(True)
plt.tight_layout()

# Vis graf
plt.show()
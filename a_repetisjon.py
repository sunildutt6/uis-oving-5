#Skriv en funksjon som beregner og returnerer total strøm basert på målt
#strøm i to retninger. Formelen for dette er den samme som for euklidsk distanse, 𝑡𝑜𝑡𝑎𝑙 =
#√𝑟𝑒𝑡𝑛𝑖𝑛𝑔12 + 𝑟𝑒𝑡𝑛𝑖𝑛𝑔22
import math
import numpy as np

# Oppgave a
def total_stroem(retning1, retning2):
    euklidisk_distance = math.sqrt(retning1**2 + retning2**2)
    return euklidisk_distance

print(total_stroem(3, 4))  # forventer 5.0

# Eksempel med numpy-arrays (oppgave d)
retning1 = np.array([0.1, 0.2, 0.3])
retning2 = np.array([0.4, 0.5, 0.6])


total = np.sqrt(retning1**2 + retning2**2)
print(total)

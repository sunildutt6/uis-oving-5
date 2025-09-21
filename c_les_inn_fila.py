# Leser inn tidevannsdata_csv.txt
def les_tidevannsdata(filnavn):
    tid = []
    retning1 = []
    retning2 = []

    with open(filnavn, "r", encoding="utf-8") as fil:
        next(fil)  # hopper over overskriftslinjen
        for linje in fil:
            deler = linje.strip().split(";")
            if len(deler) == 3:  # sjekk at linjen har 3 verdier
                t = float(deler[0])
                r1 = float(deler[1])
                r2 = float(deler[2])

                tid.append(t)
                retning1.append(r1)
                retning2.append(r2)

    return tid, retning1, retning2


# Test funksjonen
tid, r1, r2 = les_tidevannsdata("tidevannsdata_csv.txt")

print("Tid (første 5):", tid[:5])
print("Retning1 (første 5):", r1[:5])
print("Retning2 (første 5):", r2[:5])

import math
import numpy as np
import matplotlib.pyplot as plt

# a) total strøm for ett punkt
def total_stroem(r1, r2):
    return math.sqrt(r1**2 + r2**2)

# c) les filen til tre lister
def les_tidevannsdata(filnavn="tidevannsdata_csv.txt"):
    tid, r1, r2 = [], [], []
    with open(filnavn, "r", encoding="utf-8") as f:
        next(f)  # hopp over header: "tid; retning1; retning2"
        for linje in f:
            if not linje.strip():
                continue
            a, b, c = [x.strip() for x in linje.strip().split(";")]
            tid.append(float(a))
            r1.append(float(b))
            r2.append(float(c))
    return np.array(tid), np.array(r1), np.array(r2)

# --- kjør ---
tid, r1, r2 = les_tidevannsdata("tidevannsdata_csv.txt")

# d) total strøm (vektorisert)
total = np.sqrt(r1**2 + r2**2)       # eller: np.fromiter((total_stroem(x,y) for x,y in zip(r1,r2)), float)

# e) plott
plt.plot(tid, total, label="Total vannstrøm")
plt.xlabel("Tid")
plt.ylabel("Total vannstrøm")
plt.title("Total vannstrøm over tid")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()

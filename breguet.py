"""Jet ucagi icin Breguet menzil ve havada kalis hesabi (ISA atmosferi ile).

Yontem: Sabit irtifa ve sabit Mach'ta ucak yakit yakip hafifledikce CL degisir,
dolayisiyla L/D de degisir. Bu yuzden yakit agirligi uzerinden sayisal integral
alinir:  dR = (V / c) * (L/D) * dW / W
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# ---------- ISA (0-20 km) ----------
T0, P0, L = 288.15, 101325.0, 0.0065
R, G, GAMMA, H_TROP = 287.05287, 9.80665, 1.4, 11000.0

def isa(h):
    t = T0 - L * min(h, H_TROP)
    p = P0 * (t / T0) ** (G / (R * L))
    if h > H_TROP:
        p *= np.exp(-G * (h - H_TROP) / (R * t))
    return t, p, p / (R * t), np.sqrt(GAMMA * R * t)  # T, p, rho, a

# ---------- Ornek ucak (genel, varsayimsal is ucagi) ----------
S = 30.0            # kanat alani [m^2]
CD0 = 0.020         # parazit surukleme katsayisi
AR, E_OSW = 8.0, 0.8
K = 1.0 / (np.pi * AR * E_OSW)   # induklenmis surukleme faktoru
TSFC = 0.6 / 3600   # [1/s]  (0.6 kg/(kgf.h) civari tipik turbofan degeri)
W_TO = 15000 * G    # kalkis agirligi [N]
W_FUEL = 4000 * G   # yakit agirligi [N]

def cd(cl):
    return CD0 + K * cl**2

def menzil(h, mach, w0=W_TO, wf=W_FUEL, adim=400):
    """Sabit irtifa ve Mach'ta menzil [km] ve havada kalis [saat]."""
    _, _, rho, a = isa(h)
    v = mach * a
    w1 = w0 - wf
    w = np.linspace(w0, w1, adim)                 # agirlik azalir
    cl = 2 * w / (rho * v**2 * S)
    ld = cl / cd(cl)
    # dR = (V/c)(L/D) dW/W ; dE = (1/c)(L/D) dW/W
    d = -np.diff(w) / ((w[:-1] + w[1:]) / 2)
    ld_ort = (ld[:-1] + ld[1:]) / 2
    menzil_m = np.sum(v / TSFC * ld_ort * d)
    kalis_s = np.sum(1 / TSFC * ld_ort * d)
    return menzil_m / 1000, kalis_s / 3600

if __name__ == "__main__":
    # Tek nokta ornegi
    m, e = menzil(11000, 0.75)
    print(f"11 km, Mach 0.75: menzil = {m:.0f} km, havada kalis = {e:.2f} saat")

    # Grafik 1: Menzil - Mach (farkli irtifalar)
    machs = np.linspace(0.4, 0.9, 60)
    plt.figure(figsize=(7, 4.5))
    for h in (6000, 9000, 11000):
        plt.plot(machs, [menzil(h, M)[0] for M in machs], label=f"{h/1000:.0f} km")
    plt.xlabel("Mach sayisi"); plt.ylabel("Menzil [km]")
    plt.title("Menzil - Mach (farkli irtifalar)")
    plt.grid(alpha=.3); plt.legend(); plt.tight_layout()
    plt.savefig("menzil_mach.png", dpi=150); plt.close()

    # Grafik 2: Menzil - irtifa (Mach 0.75)
    hs = np.linspace(1000, 15000, 60)
    plt.figure(figsize=(7, 4.5))
    plt.plot(hs / 1000, [menzil(h, 0.75)[0] for h in hs])
    plt.xlabel("Irtifa [km]"); plt.ylabel("Menzil [km]")
    plt.title("Menzil - irtifa (Mach 0.75)")
    plt.grid(alpha=.3); plt.tight_layout()
    plt.savefig("menzil_irtifa.png", dpi=150); plt.close()
    print("Grafikler kaydedildi.")

"""EMC-Echo v3 - demo na DANYCH SYNTETYCZNYCH.
Klasyczny fingerprint (odleglosc poziomow od bazy) vs EMC-Echo v3:
  C_est  - pojemnosc filtra wejsciowego z pradu kondensatora (K2)       -> zdrowie filtra
  R_ekr  - K4/K3 = prad calego kabla (z ekranem) / prad samych zyl      -> zdrowie ekranu/bondingu
  M_SRK  - zapas do limitu pradu zaklocajacego w pasmie obwodu torowego -> skutek dla SRK
Zdarzenia: dzien 100 zmiana PWM (normalna), od dnia 200 powolna degradacja filtra, dzien 300 uszkodzenie ekranu.
Uruchom: python demo_v3.py <folder_wyjsciowy>
"""
import sys, numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

out = sys.argv[1] if len(sys.argv) > 1 else "."
rng = np.random.default_rng(5)
N = 400; t = np.arange(N)
T_PWM, T_FILT, T_EKR = 100, 200, 300
src = np.ones(N); src[T_PWM:] = 1.7                         # zmiana PWM: zrodlo +70 %
C = np.full(N, 100.0); C[T_FILT:] -= np.linspace(0, 25, N - T_FILT)   # pojemnosc [% nominalnej]
leak = np.full(N, 0.10); leak[T_EKR:] = 0.28                # czesc CM, ktora nie wraca ekranem
n = lambda s=0.02: 1 + s * rng.standard_normal(N)
K3 = src * n()                                   # zyly bez ekranu (zrodlo CM)
K4 = leak * K3 * n(0.04)                          # caly kabel z ekranem
C_est = C * n(0.012)
# zapas do limitu SRK [dB]: maleje, gdy filtr slabnie (rezonans w strone pasma obwodu) i gdy rosnie zrodlo niskoczest.
M = 12 - 20*np.log10(1 + 0.15*(src-1)) - 0.35*(100 - C) + 0.4*rng.standard_normal(N)
# klasyczny fingerprint: poziomy (K3, K4, prad kondensatora) bez rozumienia drogi
X = np.log10(np.vstack([K3, K4, src*(100/C_est)]).T)
mu, sd = X[:60].mean(0), X[:60].std(0)
d = np.sqrt((((X - mu)/sd)**2).sum(1)); thr = 6

def cusum(x, base_n=60, down=True, k=1.0, h=8):
    m, s = x[:base_n].mean(), x[:base_n].std(); S = np.zeros(N)
    for i in range(1, N):
        z = (m - x[i])/s if down else (x[i] - m)/s
        S[i] = max(0, S[i-1] + z - k)
    return int(np.argmax(S > h)) if (S > h).any() else None
R = K4 / K3
dC, dR = cusum(C_est, down=True), cusum(R, down=False)

C1, C2, RED, GR = "#1f5f8b", "#e06c1f", "#c0392b", "#7a7a7a"
plt.rcParams.update({"font.size": 11, "axes.spines.top": False, "axes.spines.right": False})
fig, ax = plt.subplots(4, 1, figsize=(11, 9.6), sharex=True)
ev = [(T_PWM, "zmiana PWM (normalna)"), (T_FILT, "start degradacji filtra"), (T_EKR, "uszkodzenie ekranu")]
for a in ax:
    for x, _ in ev: a.axvline(x, color=C2, ls=":", lw=1.3)
for x, s in ev: ax[0].text(x + 3, thr*3.3, s, color=C2, fontsize=9)
ax[0].plot(t, np.minimum(d, thr*3.85), color=GR); ax[0].axhline(thr, color=RED, ls="--"); ax[0].set_ylim(0, thr*4)
fa = int(np.argmax(d[T_PWM:] > thr)) + T_PWM
ax[0].annotate("FAŁSZYWY ALARM (to tylko zmiana PWM)", (fa, min(d[fa], thr*3.9)), (fa + 15, thr*0.35), color=RED, fontsize=10, fontweight="bold", arrowprops=dict(arrowstyle="->", color=RED))
ax[0].set_ylabel("odległość\nod bazy")
ax[0].set_title("A) Klasyczny fingerprint: alarm przy każdej zmianie – nie odróżnia „gazu” od zepsutego tłumika", loc="left", fontsize=11)
ax[1].plot(t, C_est, color=C1); ax[1].axhline(90, color=RED, ls="--", lw=1)
if dC: ax[1].axvline(dC, color=RED, lw=1.2)
ax[1].set_ylabel("C_est filtra\n[% nominalnej]")
ax[1].set_title(f"B) Tłumik 1 – filtr (K2): PWM bez zmian ✔, degradacja → alarm po {dC - T_FILT} dniach: „zmierz kondensatory filtra”", loc="left", fontsize=11)
ax[2].plot(t, R, color=C1); ax[2].axhline(0.10*1.4, color=RED, ls="--", lw=1)
if dR: ax[2].axvline(dR, color=RED, lw=1.2)
ax[2].set_ylabel("R_ekr = K4/K3")
ax[2].set_title("C) Tłumik 2 – ekran (K4/K3): PWM i filtr bez zmian ✔, uszkodzenie → „sprawdź ekran / bonding”", loc="left", fontsize=11)
ax[3].plot(t, M, color=C1); ax[3].axhline(3, color=RED, ls="--", lw=1)
ax[3].set_ylabel("zapas do limitu\nSRK [dB] (K1)"); ax[3].set_xlabel("czas eksploatacji [dni]")
ax[3].set_title("D) Skutek (K1): słabnący filtr zjada zapas do limitu obwodu torowego – ostrzegamy, ZANIM zadziała wyłącznik", loc="left", fontsize=11)
fig.text(0.99, 0.004, "DANE SYNTETYCZNE – ilustracja zasady, nie dowód skuteczności w eksploatacji", ha="right", fontsize=9, color=RED, style="italic")
fig.tight_layout(rect=(0, 0.02, 1, 1))
fig.savefig(f"{out}/demo_v3.png", dpi=160)
print("C alarm", dC, "| ekran alarm", dR, "| klasyczny", fa)

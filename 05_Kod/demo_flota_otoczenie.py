"""EMC-Echo - demo 2 na DANYCH SYNTETYCZNYCH: porownanie floty w tym samym miejscu trasy.
5 tramwajow/pociagow przejezdza te sama trase. Na km 12 jest obcy nadajnik (otoczenie),
a pojazd nr 3 ma zdegradowany filtr (usterka). Zaklocenie widoczne u WSZYSTKICH = otoczenie,
odchylenie tylko u JEDNEGO = usterka pojazdu.
Uruchom: python demo_flota_otoczenie.py <folder_wyjsciowy>
"""
import sys, numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

out = sys.argv[1] if len(sys.argv) > 1 else "."
rng = np.random.default_rng(11)
km = np.linspace(0, 30, 301)
ext = 6.0 * np.exp(-((km - 12) / 0.6) ** 2)          # obcy nadajnik przy km 12 [dB]
cols = ["#1f5f8b", "#5b8db8", "#c0392b", "#7a9c3c", "#8e6bb0"]
plt.rcParams.update({"font.size": 11, "axes.spines.top": False, "axes.spines.right": False})
fig, ax = plt.subplots(2, 1, figsize=(11, 7), sharex=True)
for v in range(5):
    ant = 20 + ext + 0.6 * rng.standard_normal(km.size)                     # antena dachowa
    il = 26 - (6 if v == 2 else 0) - 0.5 * ext + 0.4 * rng.standard_normal(km.size)  # IL_proxy
    lab = f"pojazd {v+1}" + (" (zdegradowany filtr)" if v == 2 else "")
    lw = 2.2 if v == 2 else 1.2
    ax[0].plot(km, ant, color=cols[v], lw=lw, label=lab)
    ax[1].plot(km, il, color=cols[v], lw=lw, label=lab)
for a in ax:
    a.axvspan(11, 13, color="#e06c1f", alpha=0.12)
ax[0].text(14, 23.6, "km 12: skok u WSZYSTKICH pojazdów\n→ OTOCZENIE (obcy nadajnik),\n   nie usterka – brak alarmu serwisowego", color="#e06c1f", fontsize=10)
ax[0].set_ylabel("antena dachowa\n[dB, j.u.]")
ax[0].set_title("A) Antena: zakłócenie w tym samym miejscu trasy u całej floty = otoczenie", loc="left", fontsize=11)
ax[0].legend(loc="upper right", fontsize=8, frameon=False, ncol=2)
ax[1].axhline(23, color="#c0392b", ls="--", lw=1); ax[1].set_ylim(15.3, 28.5); ax[0].set_ylim(17.5, 29.5)
ax[1].text(14, 16.0, "pojazd 3 odstaje od floty na CAŁEJ trasie\n→ USTERKA: 'sprawdź filtr pojazdu 3'", color="#c0392b", fontsize=10, fontweight="bold")
ax[1].set_ylabel("IL_proxy [dB]\n= 20·log(S2/S1)")
ax[1].set_xlabel("pozycja na trasie [km]  (kolej: odometria + balisy · tramwaj: GPS / transpondery zwrotnic)")
ax[1].set_title("B) Tłumienie filtra: lokalny spadek u wszystkich = otoczenie; stałe odchylenie jednego = usterka", loc="left", fontsize=11)
fig.text(0.99, 0.005, "DANE SYNTETYCZNE – ilustracja zasady, nie dowód skuteczności w eksploatacji", ha="right", fontsize=9, color="#c0392b", style="italic")
fig.tight_layout(rect=(0, 0.02, 1, 1))
fig.savefig(f"{out}/demo2_flota_otoczenie.png", dpi=160)
print("ok")

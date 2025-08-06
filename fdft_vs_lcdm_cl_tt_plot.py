import numpy as np
import matplotlib.pyplot as plt

# Simulated ell range and synthetic spectra
ell = np.arange(2, 2501)

# Baseline ΛCDM-like spectrum
C_ell_LCDM = 1e3 * (ell / 80) ** (-0.35) * np.exp(-ell / 2000)
C_ell_LCDM *= (1 + 0.1 * np.exp(-(ell - 220) ** 2 / (2 * 50 ** 2)))  # 1st acoustic peak

# FDFT: same peaks, +8% power at low-ℓ
C_ell_FDFT = C_ell_LCDM.copy()
C_ell_FDFT[ell < 30] *= 1.08

# --- Plot style (dark background for academic figures) ---
plt.style.use("dark_background")
plt.rcParams.update({
    "figure.dpi": 160,
    "savefig.dpi": 300,
    "font.size": 12,
    "axes.labelsize": 14,
    "axes.titlesize": 16,
    "legend.fontsize": 11,
    "xtick.labelsize": 12,
    "ytick.labelsize": 12,
    "axes.linewidth": 1.0,
    "grid.alpha": 0.3,
    "grid.linestyle": "--",
    "mathtext.fontset": "stix",
    "font.family": "STIXGeneral",
})

# --- Create figure ---
fig, ax = plt.subplots(figsize=(9.5, 6.5))

# Plot spectra
ax.plot(ell, C_ell_LCDM, color="#ff6b6b", lw=2.0, label=r"$\Lambda$CDM")
ax.plot(ell, C_ell_FDFT, color="#4dabf7", lw=2.5, label="FDFT")

# Low-ell highlight
ax.axvspan(2, 30, color="white", alpha=0.05)
ax.text(15, max(C_ell_LCDM) * 0.6, "low-$\ell$\nregion", ha="center", va="center", fontsize=11, color="white")

# Acoustic peak lines (approximate Planck positions)
for peak in [220, 530, 1000]:
    ax.axvline(peak, color="white", lw=1.2, ls="--", alpha=0.5)
    ax.text(peak, 2e3, f"{peak}", ha="center", va="bottom", fontsize=10, color="white")

# Axes and scale
ax.set_title(r"Angular Power Spectrum $C_\ell^{TT}$: FDFT vs $\Lambda$CDM", pad=12)
ax.set_xlabel(r"Multipole moment $\ell$")
ax.set_ylabel(r"$\ell(\ell+1)C_\ell^{TT}$  [$\mu$K$^2$]")
ax.set_xlim(2, 2500)
ax.set_ylim(1e-1, 1e4)
ax.set_yscale("log")

# Grid and ticks
ax.grid(True, which="both", alpha=0.3)
ax.minorticks_on()
ax.tick_params(axis="both", which="both", direction="in", top=True, right=True)

# Legend
ax.legend(frameon=False, loc="upper right")

# Save figure
out_path = "sectionX_fdft_vs_lcdm_CTT_dark.png"
plt.tight_layout()
plt.savefig(out_path, bbox_inches="tight", facecolor=fig.get_facecolor())
plt.show()

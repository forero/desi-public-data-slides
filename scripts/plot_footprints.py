"""DR1 footprint and EDR rosettes from the public tile lists.
Inputs: tiles-iron.csv and tiles-fuji.csv from
https://data.desi.lbl.gov/public/{dr1,edr}/spectro/redux/{iron,fuji}/
Usage: python3 scripts/plot_footprints.py tiles-iron.csv tiles-fuji.csv"""
import sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from astropy.table import Table

RAD = 1.62    # DESI focal-plane radius in degrees
RA0 = 120.0   # RA at the centre of the map


def circle(ra, dec, r=RAD, n=60):
    """Points of a small circle on the sphere (degrees)."""
    t = np.radians(np.linspace(0, 360, n))
    d0, a0, rr = np.radians(dec), np.radians(ra), np.radians(r)
    d = np.arcsin(np.sin(d0) * np.cos(rr) + np.cos(d0) * np.sin(rr) * np.cos(t))
    a = a0 + np.arctan2(np.sin(t) * np.sin(rr) * np.cos(d0), np.cos(rr) - np.sin(d0) * np.sin(d))
    return np.degrees(a), np.degrees(d)


def to_xy(ra, dec):
    lon = (np.asarray(ra) - RA0 + 180) % 360 - 180
    return np.radians(-lon), np.radians(dec)   # east to the left


def sky_axes(ax):
    ax.grid(True, lw=0.4, color="0.8")
    ticks = np.arange(-150, 181, 30)
    ax.set_xticks(np.radians(ticks))
    ax.set_xticklabels([f"{(RA0 - t) % 360:.0f}" for t in ticks], fontsize=7, color="0.4")
    ax.tick_params(axis="y", labelsize=7, labelcolor="0.4")


def draw_tiles(ax, tiles, color, alpha):
    for ra, dec in zip(tiles["TILERA"], tiles["TILEDEC"]):
        x, y = to_xy(*circle(ra, dec))
        if np.ptp(x) > np.pi:      # tile crosses the map edge: skip
            continue
        ax.add_patch(Polygon(np.c_[x, y], closed=True, fc=color, ec="none", alpha=alpha))


iron = Table.read(sys.argv[1])
fuji = Table.read(sys.argv[2])

# DR1: main survey, dark and bright
fig, axs = plt.subplots(1, 2, figsize=(12, 3.6), subplot_kw={"projection": "mollweide"})
for ax, prog, col in zip(axs, ["dark", "bright"], ["#1f4e9c", "#c0602a"]):
    t = iron[(iron["SURVEY"] == "main") & (iron["PROGRAM"] == prog)]
    draw_tiles(ax, t, col, 0.25)
    sky_axes(ax)
    ax.set_title(f"DR1 main survey, {prog}: {len(t)} tiles", fontsize=11)
fig.tight_layout()
fig.savefig("figs/footprint_dr1.png", dpi=200)

# EDR: all SV tiles and the 20 SV3 rosettes
sv = fuji[np.isin(fuji["SURVEY"], ["cmx", "sv1", "sv2", "sv3"])]
sv3 = fuji[fuji["SURVEY"] == "sv3"]
fig = plt.figure(figsize=(12, 3.8))
ax = fig.add_subplot(1, 2, 1, projection="mollweide")
draw_tiles(ax, sv[sv["SURVEY"] != "sv3"], "0.5", 0.35)
draw_tiles(ax, sv3, "#b2182b", 0.5)
sky_axes(ax)
# count rosettes: group SV3 tile centres closer than 1 deg
cen = []
for ra, dec in zip(sv3["TILERA"], sv3["TILEDEC"]):
    if not any(abs(ra - r) * np.cos(np.radians(dec)) < 1 and abs(dec - d) < 1 for r, d in cen):
        cen.append((ra, dec))
ax.set_title(f"EDR: SV tiles (grey) and the {len(cen)} SV3 rosettes (red)", fontsize=11)

# zoom on one rosette: the SV3 tiles around the first rosette centre
ax2 = fig.add_subplot(1, 2, 2)
c_ra, c_dec = np.median(sv3["TILERA"][:1]), np.median(sv3["TILEDEC"][:1])
near = sv3[(np.abs(sv3["TILERA"] - c_ra) < 3) & (np.abs(sv3["TILEDEC"] - c_dec) < 3)]
# number of tiles covering each point (small-angle approximation)
g_ra = np.linspace(c_ra - 2.2, c_ra + 2.2, 400) / 1.0
g_dec = np.linspace(c_dec - 2.0, c_dec + 2.0, 400)
GR, GD = np.meshgrid(g_ra, g_dec)
cnt = np.zeros_like(GR)
for ra, dec in zip(near["TILERA"], near["TILEDEC"]):
    dx = (GR - ra) * np.cos(np.radians(dec))
    cnt += (dx**2 + (GD - dec)**2) < RAD**2
im = ax2.pcolormesh(GR, GD, np.where(cnt > 0, cnt, np.nan), cmap="Reds", shading="auto")
fig.colorbar(im, ax=ax2, label="tiles covering", shrink=0.8)
for ra, dec in zip(near["TILERA"], near["TILEDEC"]):
    a, d = circle(ra, dec)
    ax2.plot(a, d, color="k", lw=0.3, alpha=0.5)
ax2.plot(near["TILERA"], near["TILEDEC"], "k.", ms=3)
ax2.set_aspect(1 / np.cos(np.radians(c_dec)))
ax2.invert_xaxis()
ax2.set_xlabel("RA [deg]"); ax2.set_ylabel("Dec [deg]")
ax2.set_title(f"One rosette: {len(near)} SV3 tiles, slightly offset", fontsize=11)
fig.tight_layout()
fig.savefig("figs/footprint_edr.png", dpi=200)
print(len(iron[iron["SURVEY"] == "main"]), len(sv), len(sv3), len(near), len(cen))

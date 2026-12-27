"""Figures for the /vegan/ page.

1. My cumulative diet emissions, September 2018 to the end of 2052, against an
   average UK meat-eater diet (both scaled to my roughly 1,800 kcal a day).
2. Cumulative diet emissions of 100 average UK meat-eaters who switch to a vegan
   diet on 1 January 2027, to the end of 2052 (at the study's 2,000 kcal a day).

Run from the repository root:
    python markdown_generator/vegan_emissions_plot.py

Writes images/vegan-cumulative-emissions.{png,pdf} and
images/vegan-100-people-emissions.{png,pdf} (PNG at 300 dpi).
Style follows the AIME plot style guide (ailab-bio/templates).
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker

# --- AIME palette and style ---------------------------------------------
DEEP_TEAL     = "#2D4F54"
ROYAL_PURPLE  = "#7B539E"
SOFT_LAVENDER = "#B8A0D2"
FOREST_GREEN  = "#5A9448"
MUTED_PLUM    = "#9E4A78"
DARK_SLATE    = "#3A3D4A"
AIME_PALETTE = [DEEP_TEAL, ROYAL_PURPLE, SOFT_LAVENDER, FOREST_GREEN, MUTED_PLUM, DARK_SLATE]

plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["Helvetica", "Arial", "DejaVu Sans"],
    "font.size": 11,
    "axes.facecolor": "white",
    "axes.edgecolor": DARK_SLATE,
    "axes.linewidth": 1.2,
    "axes.labelcolor": DARK_SLATE,
    "axes.labelsize": 11,
    "axes.spines.top": True,
    "axes.spines.right": True,
    "axes.prop_cycle": plt.cycler("color", AIME_PALETTE),
    "axes.grid": False,
    "xtick.color": DARK_SLATE,
    "ytick.color": DARK_SLATE,
    "xtick.labelsize": 9.5,
    "ytick.labelsize": 9.5,
    "xtick.major.width": 1.0,
    "ytick.major.width": 1.0,
    "xtick.major.size": 4.5,
    "ytick.major.size": 4.5,
    "xtick.minor.visible": False,
    "ytick.minor.visible": False,
    "xtick.direction": "out",
    "ytick.direction": "out",
    "legend.frameon": False,
    "legend.fontsize": 9.5,
    "legend.labelcolor": DARK_SLATE,
    "figure.facecolor": "white",
    "figure.dpi": 150,
    "savefig.dpi": 300,
    "savefig.bbox": "tight",
    "savefig.facecolor": "white",
    "lines.linewidth": 1.8,
    "lines.markersize": 5.5,
})

# --- Inputs ---------------------------------------------------------------
# Median diet emissions, kg CO2e per day at 2,000 kcal
# (Scarborough et al. 2023, Nature Food 4, 565-574, Table 3).
KG_PER_DAY = {"medium_meat": 7.04, "vegetarian": 4.16, "vegan": 2.47}
KCAL_SCALE = 1800 / 2000          # my roughly 1,800 kcal a day
T_PER_YEAR = {k: v * KCAL_SCALE * 365 / 1000 for k, v in KG_PER_DAY.items()}

START = 2018 + 8 / 12             # 1 September 2018, vegetarian from here
VEGAN = 2021.0                    # 1 January 2021, vegan from here
NOW   = 2027.0                    # end of December 2026
END   = 2053.0                    # end of December 2052, the year I turn 60

years = np.linspace(START, END, 2000)
meat = T_PER_YEAR["medium_meat"] * (years - START)
mine = np.where(
    years <= VEGAN,
    T_PER_YEAR["vegetarian"] * (years - START),
    T_PER_YEAR["vegetarian"] * (VEGAN - START) + T_PER_YEAR["vegan"] * (years - VEGAN),
)

def at(series, year):
    return float(np.interp(year, years, series))

# --- Plot -----------------------------------------------------------------
fig, ax = plt.subplots(figsize=(6.5, 4.0))
past, future = years <= NOW, years >= NOW

ax.fill_between(years, mine, meat, color=SOFT_LAVENDER, alpha=0.35, linewidth=0)
for series, color, width in [(meat, MUTED_PLUM, 2.4), (mine, DEEP_TEAL, 1.8)]:
    ax.plot(years[past], series[past], color=color, linewidth=width)
    ax.plot(years[future], series[future], color=color, linewidth=width, linestyle=(0, (4, 2.5)))

ax.axvline(NOW, color=DARK_SLATE, linewidth=0.8, linestyle=":")

ax.text(START + 0.6, 80, "0 = Sept. 2018,\nwhen I became\nvegetarian", fontsize=9.5,
        color=DARK_SLATE, ha="left", va="top")
ax.plot([VEGAN], [at(mine, VEGAN)], marker="o", color=DEEP_TEAL, markersize=4.5)
ax.annotate("vegan from\nJanuary 2021", xy=(VEGAN, at(mine, VEGAN)), xytext=(2019.2, 17),
            fontsize=9.5, color=DARK_SLATE, ha="left", va="bottom",
            arrowprops=dict(arrowstyle="-", color=DARK_SLATE, linewidth=0.8, shrinkB=4))

ax.text(2039.5, at(meat, 2039.5) + 3.5, "average UK meat-eater diet", color=MUTED_PLUM,
        fontsize=10, ha="right", va="bottom")
ax.text(2041.5, at(mine, 2041.5) - 3.5, "my diet", color=DEEP_TEAL, fontsize=10, ha="left", va="top")

gap_now, gap_end = at(meat, NOW) - at(mine, NOW), at(meat, END) - at(mine, END)
ax.text(NOW + 0.5, (at(meat, NOW) + at(mine, NOW)) / 2, f"{gap_now:.0f} t", fontsize=9.5,
        color=DARK_SLATE, ha="left", va="center")
ax.annotate("", xy=(END, at(meat, END)), xytext=(END, at(mine, END)),
            arrowprops=dict(arrowstyle="<->", color=DARK_SLATE, linewidth=1.0, shrinkA=0, shrinkB=0))
ax.text(END - 0.6, (at(meat, END) + at(mine, END)) / 2, f"{gap_end:.0f} t\navoided", fontsize=9.5,
        color=DARK_SLATE, ha="right", va="center")

ax.set_xlabel("Year")
ax.set_ylabel("Cumulative diet emissions (t CO$_2$e)")
ax.set_xlim(START, END + 0.9)
ax.set_ylim(0, 85)
ax.set_xticks(range(2020, 2051, 5))

fig.savefig("images/vegan-cumulative-emissions.png")
fig.savefig("images/vegan-cumulative-emissions.pdf")

print({k: round(v, 3) for k, v in T_PER_YEAR.items()})
BORN = 1992 + 9 / 12             # October 1992
print("before September 2018 at the meat-eater rate: %.1f years, %.1f t" % (
    START - BORN, T_PER_YEAR["medium_meat"] * (START - BORN)))
print("now:  meat %.1f  mine %.1f  gap %.1f" % (at(meat, NOW), at(mine, NOW), gap_now))
print("2052: meat %.1f  mine %.1f  gap %.1f" % (at(meat, END), at(mine, END), gap_end))

# --- Figure 2: 100 people switch on 1 January 2027 --------------------------
PEOPLE = 100
SWITCH = 2027.0                   # 1 January 2027
T_PER_YEAR_2000 = {k: v * 365 / 1000 for k, v in KG_PER_DAY.items()}  # per person, 2,000 kcal

years2 = np.linspace(SWITCH, END, 500)
meat2 = PEOPLE * T_PER_YEAR_2000["medium_meat"] * (years2 - SWITCH)
vegan2 = PEOPLE * T_PER_YEAR_2000["vegan"] * (years2 - SWITCH)
gap2 = meat2[-1] - vegan2[-1]

fig2, ax2 = plt.subplots(figsize=(6.5, 4.0))
ax2.fill_between(years2, vegan2, meat2, color=SOFT_LAVENDER, alpha=0.35, linewidth=0)
ax2.plot(years2, meat2, color=MUTED_PLUM, linewidth=2.4, linestyle=(0, (4, 2.5)))
ax2.plot(years2, vegan2, color=DEEP_TEAL, linewidth=1.8, linestyle=(0, (4, 2.5)))

ax2.text(2040.0, float(np.interp(2040.0, years2, meat2)) + 350, "average UK meat-eater diet",
         color=MUTED_PLUM, fontsize=10, ha="right", va="bottom")
ax2.text(2043.0, float(np.interp(2043.0, years2, vegan2)) - 250, "vegan diet",
         color=DEEP_TEAL, fontsize=10, ha="left", va="top")
ax2.annotate("", xy=(END, meat2[-1]), xytext=(END, vegan2[-1]),
             arrowprops=dict(arrowstyle="<->", color=DARK_SLATE, linewidth=1.0, shrinkA=0, shrinkB=0))
ax2.text(END - 0.5, (meat2[-1] + vegan2[-1]) / 2, f"{round(gap2, -2):,.0f} t\navoided", fontsize=9.5,
         color=DARK_SLATE, ha="right", va="center")

ax2.set_xlabel("Year")
ax2.set_ylabel("Cumulative diet emissions,\n100 people (t CO$_2$e)")
ax2.set_xlim(SWITCH, END + 0.7)
ax2.set_ylim(0, 7200)
ax2.set_xticks(range(2030, 2051, 5))
ax2.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, _: f"{v:,.0f}"))

fig2.savefig("images/vegan-100-people-emissions.png")
fig2.savefig("images/vegan-100-people-emissions.pdf")

print("100 people, per year: meat %.1f  vegan %.1f  avoided %.1f t" % (
    PEOPLE * T_PER_YEAR_2000["medium_meat"], PEOPLE * T_PER_YEAR_2000["vegan"],
    PEOPLE * (T_PER_YEAR_2000["medium_meat"] - T_PER_YEAR_2000["vegan"])))
print("100 people, end 2052: meat %.0f  vegan %.0f  avoided %.0f t" % (meat2[-1], vegan2[-1], gap2))

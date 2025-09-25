import os
import glob
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

file_path = r"C:\Projekt\training_flow\data_(träningsdata CSV)\runs_jul_aug_2025.csv"
output_dir = r"C:\Projekt\training_flow\output"
os.makedirs(output_dir, exist_ok=True)

if not os.path.exists(file_path):
    raise FileNotFoundError(f"Filen hittades inte: {file_path}")

df = pd.read_csv(file_path)

required = ["datum", "distans_km", "tidsminuter", "klockslag", "puls_bpm"]
missing = [c for c in required if c not in df.columns]
if missing:
    raise ValueError(f"Saknade kolumner: {missing}")

df["datum"] = pd.to_datetime(df["datum"], errors="coerce")
for col in ["distans_km", "tidsminuter", "puls_bpm"]:
    df[col] = pd.to_numeric(df[col], errors="coerce")

df = df.dropna(subset=["datum", "distans_km", "tidsminuter", "puls_bpm"])
df = df[(df["distans_km"] > 0) & (df["tidsminuter"] > 0)]
df = df.sort_values("datum").reset_index(drop=True)

df["tempo_min_per_km"] = df["tidsminuter"] / df["distans_km"]

def kategorisera_tid(klockslag: str) -> str:
    try:
        hour = int(str(klockslag).split(":")[0])
    except:
        return "Övrigt"
    if 5 <= hour < 11:
        return "Morgon"
    elif 11 <= hour < 14:
        return "Lunch"
    elif 14 <= hour < 23:
        return "Kväll"
    else:
        return "Övrigt"

df["tid_på_dagen"] = df["klockslag"].str.strip().apply(kategorisera_tid)

kategori_ordning = ["Morgon", "Lunch", "Kväll", "Övrigt"]
df["tid_på_dagen"] = pd.Categorical(df["tid_på_dagen"], categories=kategori_ordning, ordered=True)

for f in glob.glob(os.path.join(output_dir, "*")):
    os.remove(f)
print(f"Rensade tidigare filer i: {output_dir}")

df.to_csv(os.path.join(output_dir, "analysis.csv"), index=False)

grp = df.groupby("tid_på_dagen", observed=True).agg(
    snittempo=("tempo_min_per_km", "mean"),
    antal_pass=("tempo_min_per_km", "count"),
    snittpuls=("puls_bpm", "mean"),
    snabbaste_tempo=("tempo_min_per_km", "min"),
).reset_index()
grp.to_csv(os.path.join(output_dir, "summary_tid.csv"), index=False)

print("Nya filer sparade:", os.listdir(output_dir))

best_idx = df["tempo_min_per_km"].idxmin()
best_row = df.loc[best_idx]
print("Snabbaste passet:", best_row.to_dict())

corr = df["puls_bpm"].corr(df["tempo_min_per_km"])
print("Korrelationskoefficient puls vs tempo:", corr)

plt.figure()
plt.plot(df["datum"], df["distans_km"], marker="o", linestyle="-", color="blue")
plt.xlabel("Datum")
plt.ylabel("Distans (km)")
plt.title("Distans över tid")
plt.gcf().autofmt_xdate()
plt.tight_layout()
plt.savefig(os.path.join(output_dir, "distans_graf.png"))
plt.close()

grp_sorted = grp.sort_values("tid_på_dagen")
plt.figure()
plt.bar(grp_sorted["tid_på_dagen"], grp_sorted["snittempo"], color="skyblue")
plt.ylabel("Tempo (min/km)")
plt.xlabel("Tid på dagen")
plt.title("Snittempo per tid på dagen")
plt.tight_layout()
plt.savefig(os.path.join(output_dir, "tempo_tid.png"))
plt.close()

plt.figure()
plt.scatter(df["tempo_min_per_km"], df["puls_bpm"], alpha=0.7, color="orange", label="Pass")
m, b = np.polyfit(df["tempo_min_per_km"], df["puls_bpm"], 1)
plt.plot(df["tempo_min_per_km"], m*df["tempo_min_per_km"] + b, color="red", linestyle="--", label="Trendlinje")
plt.xlabel("Tempo (min/km)")
plt.ylabel("Puls (bpm)")
plt.title("Tempo vs Puls")
plt.legend()
plt.tight_layout()
plt.savefig(os.path.join(output_dir, "tempo_vs_puls.png"))
plt.close()

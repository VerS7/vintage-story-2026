# Generate markdown table modlist of locally installed mods

import io
import json
import os
import sys
import zipfile

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")

EXCLUDE = [
    "VSEssentials.dll",
    "VSEssentials.pdb",
    "VSSurvivalMod.dll",
    "VSSurvivalMod.pdb",
    "VSCreativeMod.dll",
    "VSCreativeMod.pdb",
]

APPDATA = os.getenv("APPDATA")
MODS_FOLDER = os.path.join(APPDATA, "VintagestoryData/Mods")

files = os.listdir(MODS_FOLDER)

mods_info = []

for file in files:
    if file in EXCLUDE:
        continue

    with zipfile.ZipFile(os.path.join(MODS_FOLDER, file), "r") as archive:
        modinfo = json.loads(archive.read("modinfo.json"))

        name = modinfo.get("name", file).replace("|", " ").replace("\n", " ")
        desc = modinfo.get("description", "").replace("|", " ").replace("\n", " ")
        vers = modinfo.get("version", "").replace("|", " ").replace("\n", " ")

        mods_info.append([name, desc, vers])

headers = ["Mod", "Description", "Version"]
col_widths = [len(str(headers[i])) for i in range(3)]
for row in mods_info:
    for i in range(3):
        col_widths[i] = max(col_widths[i], len(str(row[i])))


lines = []

header_line = (
    "| " + " | ".join(str(h).ljust(col_widths[i]) for i, h in enumerate(headers)) + " |"
)
lines.append(header_line)

separator_line = "|" + "|".join("-" * (col_widths[i] + 2) for i in range(3)) + "|"
lines.append(separator_line)

for row in mods_info:
    data_line = (
        "| "
        + " | ".join(str(cell).ljust(col_widths[i]) for i, cell in enumerate(row))
        + " |"
    )
    lines.append(data_line)

print("\n".join(lines))

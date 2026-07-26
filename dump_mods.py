# Dump mods from local machine to Mods.zip

import os
import sys
import zipfile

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
MODS_ARCHIVE = os.path.abspath("Mods.zip")

for cond in [MODS_FOLDER, APPDATA]:
    if not os.path.exists(cond):
        print(f"{cond} not found!")
        sys.exit(1)


files = os.listdir(MODS_FOLDER)

print("ZIPPING: Begin...")

with zipfile.ZipFile(MODS_ARCHIVE, "w", zipfile.ZIP_DEFLATED) as archive:
    count = 0

    for file in files:
        if file in EXCLUDE:
            continue

        count += 1
        print(f"ZIPPING: [{count}/{len(files) - len(EXCLUDE)}] {file}")
        archive.write(os.path.join(MODS_FOLDER, file), file)

print("ZIPPING: Done!")

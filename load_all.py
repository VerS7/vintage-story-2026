# Load mods and configs to Vintage Story data folder

import json
import os
import shutil
import sys
import zipfile

DATA_FOLDER = os.path.abspath("../data")  # Vintage Story data folder

MODS_FILE = os.path.abspath("Mods.zip")
MODS_DEST = os.path.join(DATA_FOLDER, "Mods")

MOD_CONFIG = os.path.abspath("ModConfig")
MOD_CONFIG_DEST = os.path.join(DATA_FOLDER, "ModConfig")

SERVER_CONFIG = os.path.join(DATA_FOLDER, "serverconfig.json")

DEFAULT_ROLE_CODE = "admin"  # Default new player role


for cond in [MODS_FILE, MODS_DEST, MOD_CONFIG, MOD_CONFIG_DEST, SERVER_CONFIG]:
    if not os.path.exists(cond):
        print(f"{cond} not found!")
        sys.exit(1)


print("--- MODS STAGE [1] ---\n")
print("UNZIPPING: Begin...")

with zipfile.ZipFile("Mods.zip", "r") as archive:
    files = archive.filelist

    for i, file in enumerate(files):
        print(f"UNZIPPING: [{i + 1}/{len(files)}] {file.filename}")
        archive.extract(file, MODS_DEST, file.filename)

print("UNZIPPING: Done!")

print("\n--- CONFIGS STAGE [2] ---\n")


def merge(src, dst):
    os.makedirs(dst, exist_ok=True)

    for item in os.listdir(src):
        src_path = os.path.join(src, item)
        dst_path = os.path.join(dst, item)

        if os.path.isdir(src_path):
            merge(src_path, dst_path)
        else:
            shutil.copy2(src_path, dst_path)
            print(f"MERGING: {src_path} to {dst_path}...")


merge(MOD_CONFIG, MOD_CONFIG_DEST)

print("\n--- PATCHING CONFIGS [2] ---\n")

print(f"PATCHING: {SERVER_CONFIG}...")

shutil.copy(SERVER_CONFIG, SERVER_CONFIG + ".bkp")

print(f"PATCHING: Backup created at {SERVER_CONFIG}.bkp")

server_config = {}

with open(SERVER_CONFIG, "r", encoding="utf-8") as file:
    server_config = json.load(file)

server_config["VerifyPlayerAuth"] = False
server_config["OnlyWhitelisted"] = False
server_config["WhitelistMode"] = 0
server_config["DefaultRoleCode"] = DEFAULT_ROLE_CODE

with open(SERVER_CONFIG, "w", encoding="utf-8") as file:
    json.dump(server_config, file, indent=4)

print("\nDone! You can restart your Vintage Story server!")

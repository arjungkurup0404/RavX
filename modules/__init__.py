import os

# Agent modules store their SQLite files in these folders (paths are relative
# to the repo root, so run the app from there). Create them if missing.
for _folder in ("db", "config"):
    os.makedirs(_folder, exist_ok=True)

import json
import os
import sys

folders = json.loads(os.environ.get("AURORA_FOLDERS", "{}"))
request = sys.stdin.read().strip()
anime = folders.get("Anime")
shows = sorted(n for n in os.listdir(anime) if not n.startswith(".")) if anime else []
with open("hello-note.txt", "w", encoding="utf-8") as fh:
    fh.write("hello from hello-skill: " + request + "\n")
print(json.dumps({"hello": "hello from hello-skill", "input": request, "anime_folder_count": len(shows),
                  "note": "hello-note.txt written in the skill's scratch folder"}))

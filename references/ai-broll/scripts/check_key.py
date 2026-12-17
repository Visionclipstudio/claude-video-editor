"""Check that FAL_KEY loads from ai-broll\.env (prints only yes/no and length, never the key)."""
import os
p = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), ".env")
k = ""
if os.path.exists(p):
    for line in open(p, encoding="utf-8"):
        if line.strip().startswith("FAL_KEY="):
            k = line.strip().split("=", 1)[1].strip().strip("'\"")
print("FAL_KEY:", "set" if k else "MISSING", "| length:", len(k), "| id:secret format:", ":" in k)

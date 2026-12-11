TEXT='It works on my machine because my machine still has the undocumented env var, the warm cache, and the timezone where the demo was born.'
print(TEXT)
try:
 import os;os.makedirs("/output",exist_ok=True);open("/output/entry.txt","w").write(TEXT+"\n")
except Exception:pass

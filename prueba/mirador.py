"""Qué dice el widget de Google sobre el clima: las palabras que puede usar, sacadas de la app misma, y el estado de ahora en dos idiomas."""
import zipfile, glob
G, M = "com.google.android.googlequicksearchbox", "prueba.mirador"
rutas = [l.split(":", 1)[1] for l in sh(f"pm path {G}").split() if l.startswith("package:")]; print(rutas)
BT = sorted(glob.glob(os.environ["ANDROID_HOME"] + "/build-tools/*"))[-1]
CLAVES = re.compile(r"soleado|nublad|lluvi|llovizna|chubasc|tormenta|nieve|nevad|granizo|aguanieve|neblina|niebla|bruma|ventoso|viento|tornado|hurac|despejad|cubierto|weather|clima", re.I)
for i, r in enumerate(rutas):
    adb("pull", r, f"/tmp/g{i}.apk", t=300)
    d = subprocess.run([BT + "/aapt2", "dump", "resources", f"/tmp/g{i}.apk"], capture_output=True, text=True, errors="replace").stdout
    nombre, n = "", 0
    for l in d.splitlines():
        m = re.match(r"\s+resource 0x\w+ (\S+)", l)
        if m: nombre = m[1]; continue
        if nombre.startswith("string/") and re.match(r'\s+\((es|es-rUS|)\) "', l) and (CLAVES.search(l) and "(es" in l or re.search("weather", nombre)) and len(l) < 160:
            n += 1
            if n < 400: print("PALABRA", i, nombre, l.strip())
    print(r, len(d), "coincidencias", n)
print(adb("install", "-r", f"{DOBLES}/{M}.apk").strip()[-40:]); sh(f"appwidget grantbind --package {M} --user 0", check=True)

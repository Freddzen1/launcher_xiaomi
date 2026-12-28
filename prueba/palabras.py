"""Qué palabras usa de verdad el widget de Google: las de su app, y las del cielo de donde está cada servidor."""
import glob
G, M = "com.google.android.googlequicksearchbox", "prueba.mirador"
NUM = int(PARTE[-1])
print(adb("install", "-r", f"{DOBLES}/{M}.apk").strip()[-40:]); sh(f"appwidget grantbind --package {M} --user 0", check=True)


def permisos():
    for p in ("ACCESS_FINE_LOCATION", "ACCESS_COARSE_LOCATION", "ACCESS_BACKGROUND_LOCATION"): sh(f"pm grant {G} android.permission.{p}")


def mira(n, antes=lambda: None):
    sh(f"am force-stop {M}"); adb("logcat", "-c"); sh(f"am start -W -n {M}/prueba.Mirador --es q {n}")
    for _ in range(5): antes(); time.sleep(5.4)
    l = [x.split("): ", 1)[-1] for x in adb("logcat", "-d", "-v", "brief", "mirador:V", "*:S").splitlines()]
    v = [x for x in l if x.startswith(f"ARBOL {n} 24 ") and ("dice=" in x or "texto=" in x)]
    print("GOOGLE DICE", n, [y for x in v for y in re.findall(r"(?:dice|texto)=«([^»]*)»", x)])


permisos(); sh("settings put secure location_mode 3; cmd location set-location-enabled true --user 0")
print(sh(f"dumpsys package {G} | grep -m1 versionName").strip(), sh("date").strip())
mira("aqui"); mira("aqui2"); foto("aqui", (0, .3, 1, .4), 500)
if NUM == 1:
    BT = sorted(glob.glob(os.environ["ANDROID_HOME"] + "/build-tools/*"))[-1]
    CLAVES = re.compile(r"soleado|nublad|lluvi|llovizna|chubasc|tormenta|nieve|nevad|granizo|aguanieve|neblina|niebla|bruma|ventoso|tornado|hurac|despejad|cubierto", re.I)
    for i, r in enumerate(l.split(":", 1)[1] for l in sh(f"pm path {G}").split() if l.startswith("package:")):
        adb("pull", r, f"/tmp/g{i}.apk", t=300)
        try: d = subprocess.run([BT + "/aapt2", "dump", "resources", f"/tmp/g{i}.apk"], capture_output=True, text=True, errors="replace", timeout=300).stdout
        except subprocess.TimeoutExpired: print(r, "tardó"); continue
        nombre, n = "", 0
        for l in d.splitlines():
            m = re.match(r"\s+resource 0x\w+ (\S+)", l)
            if m: nombre = m[1]; continue
            if nombre.startswith("string/") and re.match(r'\s+\((es|es-rUS)\) "', l) and CLAVES.search(l) and len(l) < 160:
                n += 1
                if n < 200: print("PALABRA", nombre, l.strip())
        print(r, len(d), "coincidencias", n)
if NUM == 2:
    # Como recién instalada, con la ubicación ya puesta.
    for c, la, lo in (("bergen", 60.39, 5.32), ("reikiavik", 64.15, -21.94), ("singapur", 1.35, 103.82), ("lusaka", -15.42, 28.28), ("tromso", 69.65, 18.96), ("quito", -.18, -78.47)):
        def fija(): adb("emu", "geo", "fix", str(lo), str(la))
        paso(c); sh(f"pm clear {G}"); permisos(); fija(); sh("am start -W -n com.google.android.apps.maps/com.google.android.maps.MapsActivity >/dev/null 2>&1"); fija(); time.sleep(5); fija(); mira(c, fija)
        print(sh("dumpsys location | grep -m3 -iE 'last location|last coarse'").strip()[:300])

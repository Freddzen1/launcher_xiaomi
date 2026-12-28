"""Qué dice de verdad el widget de Google sobre el clima, en ciudades con cielos distintos, al lado de Open-Meteo."""
import base64, json, urllib.request
G, M = "com.google.android.googlequicksearchbox", "prueba.mirador"
print(adb("install", "-r", f"{DOBLES}/{M}.apk").strip()[-40:]); sh(f"appwidget grantbind --package {M} --user 0", check=True)
for p in ("ACCESS_FINE_LOCATION", "ACCESS_COARSE_LOCATION", "ACCESS_BACKGROUND_LOCATION"): sh(f"pm grant {G} android.permission.{p}", check=True)
sh("settings put secure location_mode 3; cmd location set-location-enabled true --user 0"); print(sh(f"dumpsys package {G} | grep -m1 versionName").strip())
CIUDADES = [l.split() for l in """aqui 0 0
quito -0.18 -78.47
santiago -33.45 -70.66
bergen 60.39 5.32
reikiavik 64.15 -21.94
tromso 69.65 18.96
sapporo 43.06 141.35
vancouver 49.28 -123.12
singapur 1.35 103.82
kampala 0.35 32.58
lusaka -15.42 28.28
delhi 28.61 77.21
milan 45.46 9.19
sidney -33.87 151.21
manaos -3.12 -60.02
el_cairo 30.04 31.24
anchorage 61.22 -149.9
denver 39.74 -104.99""".splitlines()]


def meteo(la, lo):
    try: c = json.load(urllib.request.urlopen(f"https://api.open-meteo.com/v1/forecast?latitude={la}&longitude={lo}&current=temperature_2m,weather_code,is_day,cloud_cover,precipitation,wind_speed_10m", timeout=20))["current"]; return {k: c[k] for k in ("temperature_2m", "weather_code", "is_day", "cloud_cover", "precipitation", "wind_speed_10m")}
    except Exception as e: return repr(e)[:80]


vistos = set()
for n, la, lo in CIUDADES:
    paso(n)
    if n != "aqui":
        for _ in range(3): adb("emu", "geo", "fix", lo, la); time.sleep(1)
        print("open-meteo:", meteo(la, lo))
    sh(f"am force-stop {G}; am force-stop {M}"); adb("logcat", "-c"); sh(f"am start -W -n {M}/prueba.Mirador --es q {n}")
    for _ in range(4): adb("emu", "geo", "fix", lo, la) if n != "aqui" else None; time.sleep(6.5)
    l = [x.split("): ", 1)[-1] for x in adb("logcat", "-d", "-v", "brief", "mirador:V", "*:S").splitlines()]
    ult = "ARBOL " + n + " 24 "
    for x in l:
        if x.startswith("ARBOL"):
            if x.startswith(ult) and ("dice=" in x or "texto=" in x or "dibujo=" in x or n in ("aqui", "quito")): print(x)
        elif n == "aqui": print(x)
    if n in ("aqui", "quito", "bergen"): foto("m_" + n, (0, .3, 1, .4), 500)
    for f in sh(f"ls /data/data/{M}/files | grep '^{n}_24_'").split():
        b = adb("exec-out", "cat", f"/data/data/{M}/files/{f}", bytes_=True); h = hash(b)
        print("PNG", f, len(b), "repetido" if h in vistos else base64.b64encode(b).decode() if len(b) < 60000 else "grande"); vistos.add(h)

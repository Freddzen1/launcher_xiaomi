"""Qué palabras usa de verdad el widget de Google: cada celular se para en una ciudad con otro cielo antes de pedir el clima."""
G, M = "com.google.android.googlequicksearchbox", "prueba.mirador"
NUM = int(re.sub(r"\D", "", PARTE))
C = ["tromso 69.65 18.96|murmansk 68.97 33.08|sapporo 43.06 141.35", "bergen 60.39 5.32|londres 51.5 -0.12|reikiavik 64.15 -21.94", "lusaka -15.42 28.28|darwin -12.46 130.84|kampala 0.35 32.58", "riad 24.71 46.67|el_cairo 30.04 31.24|dubai 25.2 55.27",
     "delhi 28.61 77.21|lahore 31.55 74.34|milan 45.46 9.19", "kuala_lumpur 3.14 101.69|singapur 1.35 103.82|yakarta -6.21 106.85", "vancouver 49.28 -123.12|seattle 47.61 -122.33|portland 45.52 -122.67", "quito -0.18 -78.47|bogota 4.71 -74.07|manaos -3.12 -60.02",
     "moscu 55.75 37.62|helsinki 60.17 24.94|estocolmo 59.33 18.06", "wellington -41.29 174.78|punta_arenas -53.16 -70.91|ushuaia -54.8 -68.3"][NUM - 1].split("|")
C = [c.split() for c in C]; aca = C[0]


def lugar():
    for p in ("gps", "network", "fused"): r = sh(f"cmd location providers set-test-provider-location {p} --location {aca[1]},{aca[2]} --accuracy 12").strip(); r and print(p, r[:120])


sh("appops set com.android.shell android:mock_location allow; appops set 0 android:mock_location allow; settings put secure location_mode 3; cmd location set-location-enabled true --user 0")
for p in ("gps", "network", "fused"): sh(f"cmd location providers add-test-provider {p}; cmd location providers set-test-provider-enabled {p} true")
lugar()
for p in ("ACCESS_FINE_LOCATION", "ACCESS_COARSE_LOCATION", "ACCESS_BACKGROUND_LOCATION"): sh(f"pm grant {G} android.permission.{p}")
print(adb("install", "-r", f"{DOBLES}/{M}.apk").strip()[-40:]); sh(f"appwidget grantbind --package {M} --user 0", check=True)


def mira(k):
    lugar(); sh(f"am force-stop {M}; am force-stop {G}"); adb("logcat", "-c"); sh(f"am start -W -n {M}/prueba.Mirador --es q v{k}")
    for _ in range(3): lugar(); time.sleep(5.2)
    l = [x.split("): ", 1)[-1] for x in adb("logcat", "-d", "-v", "brief", "mirador:V", "*:S").splitlines()]
    return [y for x in l if x.startswith(f"ARBOL v{k} 14 ") for y in re.findall(r"(?:dice|texto)=«([^»]*)»", x)]


for k in range(24):
    v = mira(k); print(k, int(time.time() - T0), "s", v)
    if any("°" in x for x in v): print("GOOGLE DICE", v[-2:], "| en", aca); foto("widget", (0, .3, 1, .4), 500); break
for j, aca in enumerate(C[1:]):
    for k in range(3): v = mira(100 + j * 10 + k)
    print("GOOGLE DICE", v[-2:], "| después en", aca)
print("\n".join(l[:260] for l in adb("logcat", "-d", "-v", "brief").splitlines() if re.search("weather|location", l, re.I) and "mirador" not in l)[:3000])

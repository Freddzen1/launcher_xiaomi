"""Qué palabras usa de verdad el widget de Google: cada celular se para en una ciudad con otro cielo antes de pedir el clima."""
G, M = "com.google.android.googlequicksearchbox", "prueba.mirador"
NUM = int(re.sub(r"\D", "", PARTE))
C = """hokitika -42.72 170.97
torshavn 62.01 -6.77
galway 53.27 -9.05
coruna 43.36 -8.41
hilo 19.72 -155.08
kuching 1.55 110.34
manado 1.49 124.84
jayapura -2.53 140.72
libreville 0.39 9.45
belem -1.46 -48.50
cayena 4.93 -52.33
puerto_montt -41.47 -72.94
sitka 57.05 -135.33
harare -17.83 31.05
kigali -1.95 30.06
cusco -13.53 -71.97
santa_cruz -17.78 -63.18
darwin -12.46 130.84
chengdu 30.67 104.07
zagreb 45.81 15.98""".splitlines()[NUM - 1].split("|")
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
    if any("°" in x for x in v): print("GOOGLE DICE", v[-2:], "| en", aca, sh("date -u +%H:%M").strip()); foto("widget", (0, .3, 1, .4), 500); break
for j, aca in enumerate(C[1:]):
    for k in range(3): v = mira(100 + j * 10 + k)
    print("GOOGLE DICE", v[-2:], "| después en", aca)
print("\n".join(l[:260] for l in adb("logcat", "-d", "-v", "brief").splitlines() if re.search("weather|location", l, re.I) and "mirador" not in l)[:3000])

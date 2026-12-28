"""Qué palabras usa de verdad el widget de Google: cada celular se para en una ciudad con otro cielo antes de pedir el clima."""
G, M = "com.google.android.googlequicksearchbox", "prueba.mirador"
NUM = int(re.sub(r"\D", "", PARTE))
C = """asuan 24.09 32.90
jartum 15.55 32.53
alice_springs -23.70 133.88
lahore 31.55 74.34
piacenza 45.05 9.70
patna 25.59 85.14
quibdo 5.69 -76.66
iquitos -3.75 -73.25
cuiaba -15.60 -56.10
goiania -16.68 -49.25
antananarivo -18.91 47.54
kota_bharu 6.13 102.24
prince_rupert 54.31 -130.32
legazpi 13.14 123.74
aomori 40.82 140.74
petropavlovsk 53.02 158.65
valdez 61.13 -146.35
nuuk 64.18 -51.72
comodoro -45.86 -67.48
cairns -16.92 145.77""".splitlines()[NUM - 1].split("|")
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

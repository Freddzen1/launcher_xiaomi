"""Qué palabras usa de verdad el widget de Google, y si «Soleado» era de verdad o de muestra."""
import glob
G, M = "com.google.android.googlequicksearchbox", "prueba.mirador"
NUM = int(PARTE[-1])
print(adb("install", "-r", f"{DOBLES}/{M}.apk").strip()[-40:]); sh(f"appwidget grantbind --package {M} --user 0", check=True)


def permisos():
    for p in ("ACCESS_FINE_LOCATION", "ACCESS_COARSE_LOCATION", "ACCESS_BACKGROUND_LOCATION"): sh(f"pm grant {G} android.permission.{p}")


def lugar(la, lo):
    for p in ("gps", "network", "fused"): r = sh(f"cmd location providers set-test-provider-location {p} --location {la},{lo} --accuracy 12").strip(); r and print(p, r[:120])


def mira(n, antes=lambda: None):
    sh(f"am force-stop {M}; am force-stop {G}"); adb("logcat", "-c"); sh(f"am start -W -n {M}/prueba.Mirador --es q {n}")
    for _ in range(5): antes(); time.sleep(5.4)
    l = [x.split("): ", 1)[-1] for x in adb("logcat", "-d", "-v", "brief", "mirador:V", "*:S").splitlines()]
    v = [x for x in l if x.startswith(f"ARBOL {n} 24 ") and ("dice=" in x or "texto=" in x)]
    print("GOOGLE DICE", n, [y for x in v for y in re.findall(r"(?:dice|texto)=«([^»]*)»", x)])


permisos(); sh("settings put secure location_mode 3; cmd location set-location-enabled true --user 0")
print(sh(f"dumpsys package {G} | grep versionName").strip(), sh("date").strip())
if NUM == 1:
    BT = sorted(glob.glob(os.environ["ANDROID_HOME"] + "/build-tools/*"))[-1]
    r = sh(f"pm path {G}").split("package:")[1].split()[0]; adb("pull", r, "/tmp/g.apk", t=300)
    d = subprocess.run([BT + "/aapt2", "dump", "resources", "/tmp/g.apk"], capture_output=True, text=True, errors="replace", timeout=300).stdout; nombre, n = "", 0
    for l in d.splitlines():
        m = re.match(r"\s+resource 0x\w+ (\S+)", l)
        if m: nombre = m[1]; continue
        if re.match(r"(string|drawable|layout)/", nombre) and re.search("weather|preview.*(temp|condition|glance|smartspace)|smartspace", nombre) and re.match(r"\s+\((es|es-rUS|)\) ", l) and n < 260: n += 1; print("RECURSO", nombre, l.strip()[:150])
mira("aqui"); mira("aqui2"); foto("aqui", (0, .3, 1, .4), 500)
print(sh("appops set com.android.shell android:mock_location allow; appops set 0 android:mock_location allow").strip()[:200])
for p in ("gps", "network", "fused"): print(p, sh(f"cmd location providers add-test-provider {p}; cmd location providers set-test-provider-enabled {p} true").strip()[:200])
TODAS = (("quito", -.18, -78.47), ("bergen", 60.39, 5.32), ("reikiavik", 64.15, -21.94), ("singapur", 1.35, 103.82), ("lusaka", -15.42, 28.28), ("tromso", 69.65, 18.96), ("sapporo", 43.06, 141.35), ("vancouver", 49.28, -123.12), ("manaos", -3.12, -60.02), ("santiago", -33.45, -70.66), ("nuuk", 64.18, -51.72), ("delhi", 28.61, 77.21))
for c, la, lo in TODAS[(NUM - 1) * 4:NUM * 4]:
    paso(c); lugar(la, lo)
    if NUM == 2: sh(f"pm clear {G}"); permisos(); mira(c + "0", lambda: lugar(la, lo))
    mira(c, lambda: lugar(la, lo)); print(sh("dumpsys location | grep -m3 -iE 'last location|last coarse'").strip()[:300])
adb("logcat", "-c"); sh(f"am force-stop {G}; am start -W -n {M}/prueba.Mirador --es q fin"); time.sleep(12)
print("\n".join(l[:220] for l in adb("logcat", "-d", "-v", "brief").splitlines() if re.search("weather|smartspace|clima", l, re.I) and "mirador" not in l)[:6000])

"""El Clásico igual al de main y las Galletas iguales al APK que aprobó, en el mismo celular."""
import struct
exec(compile(open(f"{AQUI}/evento.py").read().split("\ninstalar();")[0], "evento", "exec"))
CIUDAD = dict(place_name="Quito", place_latitude=-0.2, place_longitude=-78.5)
G = "com.google.android.googlequicksearchbox"
REAL = API >= 35  # ahí está la app de Google de verdad
VIEJOS = dict(weather='{"at":1,"viejo":true}'.replace('"', "&quot;"), weather_place="-0.20,-78.50", on_rain=True)


def hoja(nombre, ancho=900): foto(nombre, (0, 0, 1, 175 * D / 160 / H), ancho)
def reloj(t): sh(f"date @{int(t)} >/dev/null"); time.sleep(.5)
def hm(): return sh("date +%H:%M:%S").strip()
def uid(): return sh(f"stat -c %u /data/data/{P}").strip()


def dice():
    """Lo último que el launcher entendió del widget."""
    l = [x.split("): ", 1)[-1] for x in adb("logcat", "-d", "-v", "brief", "launcher_xiaomi:V", "*:S").splitlines() if "Google dice" in x]
    return l[-1].split("Google dice ")[-1] if l else None


def clima(palabras, grados=18):
    adb("logcat", "-c"); sh(f"am broadcast -f 32 -n {G}/prueba.Orden --es q clima --ei n {grados} --es t '{palabras}'"); time.sleep(2.2); return dice()


def caja():
    """Dónde está el dibujo del clima, en puntos de la pantalla de verdad."""
    for n in pantalla():
        t = (n.get("text") or "") + " " + (n.get("content-desc") or ""); b = list(map(int, re.findall(r"\d+", n.get("bounds"))))
        if P in n.get("package", "") and len(b) == 4 and b[1] < dp(190) and ("°" in t or "grados" in t):
            m = dp(4); return [max(0, b[0] - m), max(0, b[1] - (m if b[3] - b[1] > dp(34) else dp(36))), min(W, b[2] + m), b[3] + m], t.strip()
    return None, None


def banda(nombre, cuantas=16, antes="true", aumento=2, cada=1, donde=None, pausa=.4):
    """Muchas capturas seguidas, solo del pedazo del clima. Devuelve cuánto cambió entre una y otra, con su segundo."""
    c = donde or caja()[0]
    if not c: sh(antes); fallas.append(f"{nombre}: no encuentro el clima: {textos(dp(190))}"); return []
    crudo = adb("exec-out", "screencap", bytes_=True); rw, rh = struct.unpack("<II", crudo[:8]); cab = len(crudo) - rw * rh * 4; e = rw / W
    y0, y1, x0, x1 = int(c[1] * e), int(c[3] * e), int(c[0] * e), int(c[2] * e)
    sh("rm -f /data/local/tmp/b*.raw")
    o = sh(f"{antes}; for i in $(seq 1 {cuantas}); do cut -d' ' -f1 /proc/uptime; screencap | tail -c +{cab + y0 * rw * 4 + 1} | head -c {(y1 - y0) * rw * 4} > /data/local/tmp/b$i.raw; sleep {pausa}; done", t=170)
    t = [float(x) for x in re.findall(r"^(\d+\.\d+)\s*$", o, re.M)]; f = []
    for i in range(1, cuantas + 1): f.append(f"/tmp/b{i}.raw"); adb("pull", f"/data/local/tmp/b{i}.raw", f[-1])
    r = subprocess.run(["java", f"{AQUI}/Banda.java", f"{API}_{nombre}", str(rw), str(x0), str(x1), str(aumento), str(cada), *f], capture_output=True, text=True); print(r.stdout if r.returncode == 0 else r.stderr[:500])
    d = [int(x) for x in (re.findall(r"^CAMBIOS \S+ (.*)$", r.stdout, re.M) or [""])[0].split()]
    r = [(round(t[i + 1] - t[0], 1), d[i]) for i in range(min(len(d), len(t) - 1))]; print(nombre, "pantalla", rw, rh, "caja", c, "| segundo y puntos que cambiaron:", r); return r


def movio(que, r, desde, hasta, debe):
    v = [c for t, c in r if desde <= t <= hasta]; n = sum(c > 0 for c in v)
    print(f"{que}: de {desde} a {hasta} s cambió en {n} de {len(v)}")
    if not v: fallas.append(f"{que}: sin capturas de {desde} a {hasta} s")
    elif debe and n < len(v) * .6: fallas.append(f"{que}: casi no se movió: {r}")
    elif not debe and n: fallas.append(f"{que}: siguió moviéndose: {r}")


def trabajo(s):
    """Cuánto procesador usa el launcher en [s] segundos, en centésimas de segundo por segundo."""
    def lee(): x = sh(f"cat /proc/$(pidof {P})/stat").rsplit(")", 1)[-1].split(); return int(x[11]) + int(x[12])
    a = lee(); time.sleep(s); return round((lee() - a) / s, 1)


def red(): return [re.sub(r"\s+", " ", l).strip() for c in ("iptables", "ip6tables") for l in sh(f"{c} -nvxL OUTPUT | grep -i 'owner uid match {uid()}'").splitlines()]
def apaga(): sh("svc power stayon false; input keyevent SLEEP"); time.sleep(4)
PRENDE = "input keyevent WAKEUP; wm dismiss-keyguard; svc power stayon true; sleep 0.3"



VERSIONES = (("main", "apk_main/launcher-final.apk"), ("aprobado", "apk_41/launcher-final.apk"), ("nuevo", APK))
NUEVO = APK
UNA = dict(tarjetas=(), cuentas=("weather", "whatsapp"))
PALABRAS = [None] if REAL else ["Lluvia", "Soleado", "Algo que no conozco"]
hechas = {}


def pedazo(nombre):
    """El bloque de «De un vistazo», sin la barra de arriba, tal como sale en la pantalla."""
    b = adb("exec-out", "screencap", bytes_=True); w, h = struct.unpack("<II", b[:8]); b = b[len(b) - w * h * 4:]; e = w / W
    f = f"/tmp/{nombre}.raw"; open(f, "wb").write(b[int(dp(40) * e) * w * 4:int(dp(190) * e) * w * 4]); return f, w


for v, apk in VERSIONES:
    paso(f"versión {v}"); APK = apk; instalar()
    if v == "main":
        apps(); sh(f"appwidget grantbind --package {P} --user 0; settings put global auto_time 0; locksettings set-disabled true"); DIA = (ahora() - 5 * 3600) // 86400 * 86400 + 5 * 3600
        for p in ("ACCESS_FINE_LOCATION", "ACCESS_COARSE_LOCATION", "ACCESS_BACKGROUND_LOCATION"): sh(f"pm grant {G} android.permission.{p}") if REAL else None
        orden("com.whatsapp", "avisos", 2); orden("com.twitter.android", "fondo")
    velocidad(0)
    for d in ("CLASSIC", "EXPRESSIVE"):
        if not REAL: sh(f"date @{DIA + 14 * 3600} >/dev/null")
        caso(d, **UNA); time.sleep(3)
        for k in range(8 if REAL else 0):
            if any("°" in t for t in textos(dp(190))): break
            n = ",".join(map(str, ids().values())); sh(f"am force-stop {G}"); time.sleep(1)
            sh(f"am broadcast -a android.appwidget.action.APPWIDGET_UPDATE -n {G}/com.google.android.apps.gsa.staticplugins.smartspace.widget.SmartspaceWidgetProvider --eia appWidgetIds {n}"); time.sleep(12)
        for i, p in enumerate(PALABRAS):
            if p: print(p, clima(p, 18 + 3 * i))
            time.sleep(2.5); print(v, d, textos(dp(190))); hechas[v, d, i] = pedazo(f"{v}_{d}_{i}"); hoja(f"{v}_{d[:3].lower()}_{i}", 640)
    cierres(v)

paso("Comparar")
for a, b, d in (("main", "nuevo", "CLASSIC"), ("aprobado", "nuevo", "EXPRESSIVE"), ("aprobado", "nuevo", "CLASSIC")):
    for i, p in enumerate(PALABRAS):
        (fa, w), (fb, _) = hechas[a, d, i], hechas[b, d, i]
        r = subprocess.run(["java", f"{AQUI}/Banda.java", f"{API}_{d[:3].lower()}_{a}_{b}_{i}", str(w), "0", str(int(w * .75)), "1", "1", fa, fb], capture_output=True, text=True); print(r.stdout if r.returncode == 0 else r.stderr[:400])
        c = int((re.findall(r"^CAMBIOS \S+ (\d+)", r.stdout, re.M) or ["-1"])[0]); print(f"{d}, {p}: {a} contra {b}: {c} puntos distintos")
        if (a, d) != ("aprobado", "CLASSIC") and c: fallas.append(f"{d} con {p}: {c} puntos distintos entre {a} y {b}")

paso("Con las animaciones prendidas")
velocidad(1)
for d, debe in (("CLASSIC", False), ("EXPRESSIVE", True)):
    caso(d, **UNA); time.sleep(3 if not REAL else 8)
    if not REAL: clima("Lluvia")
    c = caja()[0]; time.sleep(12); apaga(); r = banda(f"mueve_{d[:3].lower()}", 24, PRENDE, donde=c, cada=3); movio(f"{d} al prender", r, 2.2, 7.5, debe); movio(f"{d} después", r, 12, 99, False); foto(f"pantalla_{d[:3].lower()}", ancho=720)
cierres("animaciones")

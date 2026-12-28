"""El clima en pixel art: cada palabra con su dibujo, el movimiento y el descanso, la ciudad sin internet y ninguna conexión propia."""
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


instalar(); sh("settings put global auto_time 0")
for c in ("iptables", "ip6tables"): print(c, sh(f"{c} -I OUTPUT -m owner --uid-owner {uid()} -j LOG --log-uid --log-prefix 'SALIDA '; {c} -I OUTPUT -m owner --uid-owner {uid()}").strip()[:200])
apps(); sh(f"appwidget grantbind --package {P} --user 0"); inicio(4); cierres("arranque"); print("red:", red())
if REAL:
    for p in ("ACCESS_FINE_LOCATION", "ACCESS_COARSE_LOCATION", "ACCESS_BACKGROUND_LOCATION"): sh(f"pm grant {G} android.permission.{p}")
orden("com.whatsapp", "avisos", 2); orden("com.twitter.android", "avisos", 5); orden("com.twitter.android", "fondo")
DIA = (ahora() - 5 * 3600) // 86400 * 86400 + 5 * 3600
UNA = dict(tarjetas=(), cuentas=("weather", "whatsapp"))
if not REAL: reloj(DIA + 14 * 3600)

paso("1. Lo guardado de la versión anterior")
caso(**UNA, **VIEJOS); time.sleep(3)
if REAL:
    sh("locksettings set-disabled true")
    for k in range(8):
        if any("°" in t for t in textos(dp(190))): break
        n = ",".join(str(v) for k_, v in ids().items() if "google" in k_ or "smart" in k_ or "glance" in k_) or ",".join(map(str, ids().values()))
        sh(f"am force-stop {G}"); time.sleep(1); o = sh(f"am broadcast -a android.appwidget.action.APPWIDGET_UPDATE -n {G}/com.google.android.apps.gsa.staticplugins.smartspace.widget.SmartspaceWidgetProvider --eia appWidgetIds {n}").strip()[-90:]
        time.sleep(12); print("intento", k + 1, ids(), o, textos(dp(190)), dice())
x = sh(f"cat {PREFS}")
q = [k for k in ("weather", "weather_place", "on_rain") if f'name="{k}"' in x]; print("quedan:", q, "| ciudad:", re.findall(r'name="place_\w+"[^/]*', x))
if q: fallas.append(f"no se borró lo viejo: {q}")
if "Quito" not in x: fallas.append("se perdió la ciudad guardada")
print("dice:", dice(), "| se lee:", textos(dp(190))); foto("1_inicio", ancho=720); hoja("1_arriba"); cierres("lo viejo")

if not REAL: print(clima("Lluvia", 17))
paso("4. Se mueve un rato y descansa")
time.sleep(13); movio("ya quieto", banda("4_quieto", 5), 0, 99, False); c = caja()[0]
N = 26
apaga(); r = banda("4_prende", N, PRENDE, donde=c, cada=3); movio("al prender", r, .5, 8, True); movio("después", r, 12, 99, False)
sh("am start -W -a android.settings.SETTINGS"); time.sleep(3); r = banda("4_vuelve", N, "input keyevent HOME; sleep 1.2", donde=c, cada=3); movio("al volver al inicio", r, .8, 7, True); movio("después de volver", r, 12, 99, False)
def vuelta(): sh("am start -W -a android.settings.SETTINGS"); time.sleep(3); inicio(1.5); return trabajo(7)
time.sleep(8); print("procesador del launcher, en % de un núcleo: quieto", trabajo(8), "| al volver, moviéndose", vuelta())
if not REAL: clima("Algo que no conozco"); time.sleep(3); print("  al volver, con la foto de Google", vuelta()); clima("Lluvia")
time.sleep(12); sh("dumpsys battery unplug; settings put global low_power 1; cmd power set-mode 1"); time.sleep(2); print("ahorro:", sh("settings get global low_power; dumpsys power | grep -iE 'mLowPowerModeEnabled|mSettingBatterySaverEnabled|Battery Saver is'").split("\n")[:4])
apaga(); r = banda("4_ahorro", 8, PRENDE + "; sleep 1.6", donde=c, cada=4); movio("con ahorro de batería", r, 0, 99, False); sh("cmd power set-mode 0; settings put global low_power 0; dumpsys battery reset")
velocidad(0); apaga(); r = banda("4_sin_animaciones", 8, PRENDE + "; sleep 1.6", donde=c, cada=4); movio("sin animaciones", r, 0, 99, False); velocidad(1); cierres("movimiento")

paso("5. En otra página, con el cajón y girando")
caso(tarjetas=(), cuentas=("weather", "whatsapp", "twitter", "telegram")); time.sleep(3 if not REAL else 12); hoja("5_primera")
c = caja()[0]
def pasa(): sh(f"input swipe {W * 9 // 10} {(c[1] + c[3]) // 2} {W // 10} {(c[1] + c[3]) // 2} 700") if c else deslizar(1); time.sleep(1.5)
pasa(); print("otra página:", "no se lee en Android 10" if API < 30 else textos(dp(190))); time.sleep(12); print("en otra página, procesador:", vuelta())
if not REAL: clima("Algo que no conozco"); time.sleep(3); print("  lo mismo, con la foto de Google:", vuelta()); clima("Lluvia")
hoja("5_otra"); time.sleep(11); y = (c[1] + c[3]) // 2 if c else dp(80); sh(f"input swipe {W // 10} {y} {W * 9 // 10} {y} 700"); time.sleep(.6); r = banda("5_de_vuelta", 9, cada=2, donde=c); hoja("5_vuelta"); movio("al volver a su página", r, 0, 5, True); cierres("páginas")

paso("6. El Clásico")
caso("CLASSIC", tarjetas=("greeting",), cuentas=("weather",)); time.sleep(3 if not REAL else 12); foto("6_clasico", ancho=720); print(textos(dp(190)))
if not REAL:
    for i, p in enumerate(("Soleado", "Tormentas eléctricas", "Nieve")): print(p, clima(p, 20 + i)); banda(f"6_{i + 1}", 2, aumento=2)
c = caja()[0] or c; apaga(); r = banda("6_prende", N, PRENDE, cada=3, donde=c); movio("clásico al prender", r, .5, 7, True); movio("clásico después", r, 12, 99, False); cierres("clásico")

paso("7. Los ajustes y la ciudad, sin internet")
caso(**UNA); sh("svc wifi disable; svc data disable"); time.sleep(4); print("sin internet:", sh("ping -c1 -W2 8.8.8.8 2>&1 | tail -1").strip()); ajustes(4); print(textos()); foto("7_ajustes_1", ancho=480)
if any("lluvia" in t.lower() or "open-meteo" in t.lower() for t in textos()): fallas.append("los ajustes todavía nombran la lluvia o la API")
tocar("Datitos", 2); print(textos()); foto("7_ajustes_2", ancho=480)
for _ in range(5):
    y = [int(re.findall(r"\d+", n.get("bounds"))[1]) for n in pantalla() if n.get("text") == "Tu ciudad"]
    if y and y[0] < H * 80 // 100: break
    sh(f"input swipe {W // 2} {H * 62 // 100} {W // 2} {H * 42 // 100} 500"); time.sleep(1.2)
foto("7_ajustes_3", ancho=480)
if tocar("Tu ciudad", 3):
    foto("7_ciudad_1", ancho=480); e = [n for n in pantalla() if "EditText" in n.get("class", "")]
    if e: b = list(map(int, re.findall(r"\d+", e[0].get("bounds")))); sh(f"input tap {(b[0] + b[2]) // 2} {(b[1] + b[3]) // 2}"); time.sleep(2)
    for i, t in enumerate(("cuen", "loja", "zzzz", "madrid", "rioba")):
        sh("input keyevent KEYCODE_MOVE_END; input keyevent " + " ".join(["67"] * 12)); time.sleep(.6); sh(f"input text {t}"); time.sleep(1.8); print(t, "->", textos()); foto(f"7_ciudad_{i + 2}_{t}", ancho=480)
    if tocar("Riobamba", 3): x = sh(f"cat {PREFS}"); print(re.findall(r'name="place_\w+"[^/]*', x)); foto("7_elegida", ancho=480)
    if "Riobamba" not in x: fallas.append("no se guardó la ciudad")
cierres("ajustes"); inicio(2); print("al volver:", textos(dp(190))); sh("svc wifi enable; svc data enable"); time.sleep(8)

paso("8. Sin la app de Google")
if REAL: print(sh(f"pm disable-user --user 0 {G}").strip())
else: print(adb("uninstall", G).strip())
caso(**UNA); time.sleep(3); t = textos(dp(190)); print("se lee:", t); hoja("8_sin_google")
if any("°" in x for x in t): fallas.append("sin Google sigue saliendo un clima")
ajustes(4); tocar("Datitos", 2); [sh(f"input swipe {W // 2} {H * 75 // 100} {W // 2} {H * 40 // 100} 500") or time.sleep(1.2) for _ in range(2)]; t = textos(); print(t); foto("8_ajustes", ancho=480)
if "Necesita la app de Google, que no está en este celular" not in t: fallas.append("los ajustes no dicen que falta la app de Google"); cierres("sin Google")

paso("9. Las conexiones del launcher en toda la prueba")
print("\n".join(red())); print(sh("dmesg | grep 'SALIDA ' | sed 's/.*SALIDA/SALIDA/' | cut -c1-230 | sort | uniq -c | sort -rn | head -30")); print(sh(f"dumpsys dnsresolver 2>/dev/null | grep -iE 'uid.{{0,4}}{uid()}|open-meteo' | head -20"))

"""Prende el launcher en un celular de prueba (emulador) y mira «De un vistazo» en cada caso.

Uso: probar.py <launcher.apk> <carpeta de apps de mentira> <casos|tarjetas> <ancho>x<alto>x<densidad>.
Las capturas salen en el registro.
"""
import os, re, subprocess, sys, time
import xml.etree.ElementTree as ET

APK, DOBLES, PARTE = sys.argv[1:4]
W, H, D = map(int, sys.argv[4].split("x"))
AQUI = os.path.dirname(os.path.abspath(__file__))
P = "app.lawnchair.debug"
ESCUCHA = f"{P}/com.android.launcher3.notification.NotificationListener"
PREFS = f"/data/data/{P}/shared_prefs/launcher_xiaomi_glance.xml"
fallas = []


def adb(*a, check=False, bytes_=False, t=60):
    try:
        r = subprocess.run(["adb", *a], capture_output=True, timeout=t)
    except subprocess.TimeoutExpired:
        print("tardó demasiado:", " ".join(a)[:120]); return b"" if bytes_ else ""
    if bytes_: return r.stdout
    out = (r.stdout + r.stderr).decode(errors="replace")
    if check: print("  $", " ".join(a)[:140], "->", out.strip()[:300])
    return out


def sh(c, **k): return adb("shell", c, **k)


API = int(sh("getprop ro.build.version.sdk").strip() or 0)


def foto(nombre, caja=(0, 0, 1, 1), ancho=400):
    f = f"/tmp/{API}_{nombre}.png"
    open(f, "wb").write(adb("exec-out", "screencap", "-p", bytes_=True))
    r = subprocess.run(["java", f"{AQUI}/Achicar.java", f, f"{API}_{nombre}", str(ancho), *map(str, caja)], capture_output=True, text=True)
    print(r.stdout if r.returncode == 0 else "sin captura " + r.stderr[:300])


def arriba(nombre): foto(nombre, (0, 0, 1, 190 * D / 160 / H), 640)


def cierres(donde):
    c = adb("logcat", "-b", "crash", "-d")
    if P in c:
        fallas.append(f"se cerró en {donde}")
        print(f"### CIERRE en {donde}\n" + c[:6000])
    adb("logcat", "-b", "crash", "-c")
    w = [l for l in adb("logcat", "-d", "-v", "brief", "launcher_xiaomi:V", "prueba:V", "*:S").splitlines() if l and "beginning of" not in l]
    if w: print(f"--- registro en {donde}\n" + "\n".join(w[:45]))
    adb("logcat", "-c")


def pantalla():
    for _ in range(3):
        sh("uiautomator dump /sdcard/u.xml >/dev/null 2>&1")
        x = adb("exec-out", "cat", "/sdcard/u.xml", bytes_=True).decode(errors="replace")
        try: return [n for n in ET.fromstring(x).iter("node")]
        except ET.ParseError: time.sleep(1)
    return []


def textos(alto=None):
    """Lo que se lee, con el alto de cada texto en dp: si algo sale cortado, mide menos."""
    r = []
    alto = alto or 9 ** 9
    for n in pantalla():
        y = list(map(int, re.findall(r"\d+", n.get("bounds"))))
        if len(y) == 4 and y[1] < alto:
            t = n.get("text") or (n.get("content-desc") and "«" + n.get("content-desc") + "»")
            if t: r.append(t)
    return r


def tocar(texto, espera=1.5, largo=False, cual=0, exacto=True):
    for intento in range(4):
        ns = [n for n in pantalla() if (texto == n.get("text") or texto == n.get("content-desc") if exacto else texto in (n.get("text") or "") + (n.get("content-desc") or ""))]
        if len(ns) > cual:
            a = list(map(int, re.findall(r"\d+", ns[cual].get("bounds"))))
            x, y = (a[0] + a[2]) // 2, (a[1] + a[3]) // 2
            sh(f"input swipe {x} {y} {x} {y} 900" if largo else f"input tap {x} {y}")
            time.sleep(espera); return True
        if intento < 3: sh(f"input swipe {W // 2} {H * 62 // 100} {W // 2} {H * 38 // 100} 300"); time.sleep(1)
    print(f"no encontré «{texto}»", textos()[:40]); fallas.append(f"no encontré «{texto}»"); return False


def inicio(t=4): sh("input keyevent HOME"); time.sleep(t)


def ajustes(t=4):
    sh(f"am start -W -a android.intent.action.VIEW -d lawnchair://settings/smartspace -p {P}"); time.sleep(t)


def guardar(**v):
    """Escribe los ajustes y vuelve a arrancar el launcher."""
    x = "<?xml version='1.0' encoding='utf-8' standalone='yes' ?><map>"
    for k, e in v.items():
        x += {bool: lambda: f'<boolean name="{k}" value="{str(e).lower()}"/>', int: lambda: f'<int name="{k}" value="{e}"/>',
              float: lambda: f'<float name="{k}" value="{e}"/>', str: lambda: f'<string name="{k}">{e}</string>'}[type(e)]()
    open("/tmp/p.xml", "w").write(x + "</map>")
    adb("push", "/tmp/p.xml", "/data/local/tmp/p.xml")
    sh(f"am force-stop {P}; cp /data/local/tmp/p.xml {PREFS}; chown $(stat -c %U:%G {PREFS.rsplit('/', 1)[0]}) {PREFS}; chmod 660 {PREFS}; restorecon {PREFS}; am force-stop {P}")
    time.sleep(2); ser_inicio(); inicio(6)


def orden(paquete, q, n=None, t=None):
    sh(f"am broadcast -f 32 -n {paquete}/prueba.Orden --es q {q}" + (f" --ei n {n}" if n is not None else "") + (f" --es t '{t}'" if t else ""))
    time.sleep(1)


def paso(nombre):
    print(f"\n===== {nombre} ({API}, {int(time.time() - T0)} s)", flush=True)


def espera(que, *frases):
    """Mira que en la parte de arriba del inicio salga cada frase."""
    v = " | ".join(textos(170 * D // 160))
    print("se lee:", v)
    for f in frases:
        ok = f in v
        print(("bien: " if ok else "FALTA: ") + f)
        if not ok: fallas.append(f"{que}: falta «{f}»")




T0 = time.time()
adb("root"); adb("wait-for-device"); time.sleep(2)
listo = 0
for _ in range(90):  # Android 17 se reinicia por dentro después de arrancar.
    listo = listo + 1 if "package:" in sh("pm path android") and "size" in sh("wm size") and sh("getprop sys.boot_completed").strip() == "1" else 0
    if listo == 5: break
    time.sleep(2)
sh(f"settings put secure immersive_mode_confirmations confirmed; settings put system screen_off_timeout 1800000; svc power stayon true; input keyevent 82; wm size {W}x{H}; wm density {D}")
print("celular:", sh("getprop ro.build.version.release; getprop ro.product.locale; wm size; wm density").split())
adb("logcat", "-b", "all", "-c")
CIUDAD = dict(place_name="Madrid", place_latitude=40.42, place_longitude=-3.7)
APPS = sorted(f for f in os.listdir(DOBLES) if f.endswith(".apk"))


def ser_inicio():
    if API >= 29: sh(f"cmd role add-role-holder android.app.role.HOME {P}")
    sh(f"cmd package set-home-activity {P}/app.lawnchair.LawnchairLauncher")


def instalar():
    for _ in range(6):
        r = adb("install", "-r", APK, t=180).strip(); print(r[-60:])
        if "Success" in r: break
        time.sleep(10)
    for _ in range(20):
        ser_inicio(); inicio(3)
        if P in sh("dumpsys activity activities | grep -m3 -iE 'ResumedActivity'"): break
    print("inicio:", sh("dumpsys activity activities | grep -m1 -iE 'ResumedActivity'").strip()); time.sleep(6)


def apps():
    with_ = [subprocess.Popen(["adb", "install", "-r", f"{DOBLES}/{f}"], stdout=subprocess.PIPE, stderr=subprocess.STDOUT) for f in APPS]
    for f, p in zip(APPS, with_): print(f, p.communicate()[0].decode().strip()[-90:].replace("\n", " "))
    if API >= 33:
        for f in APPS: sh(f"pm grant {f[:-4]} android.permission.POST_NOTIFICATIONS")
    sh(f"cmd notification allow_listener {ESCUCHA}", check=True)
    sh(f"pm grant {P} com.google.android.gm.permission.READ_CONTENT_PROVIDER", check=True)


def evento(minutos=25):
    c = "content://com.android.calendar"
    sh(f'content insert --uri "{c}/calendars?caller_is_syncadapter=true&account_name=p&account_type=LOCAL" --bind account_name:s:p --bind account_type:s:LOCAL --bind name:s:p --bind calendar_displayName:s:p --bind calendar_access_level:i:700 --bind ownerAccount:s:p --bind visible:i:1 --bind sync_events:i:1')
    ahora = int(time.time() * 1000)
    cid = (re.findall(r"_id=(\d+)", sh(f"content query --uri {c}/calendars --projection _id:name")) or ["1"])[-1]
    sh(f"content insert --uri {c}/events --bind calendar_id:i:{cid} --bind title:s:{"Clase:" if API < 30 else ""}Calculo --bind dtstart:l:{ahora + minutos * 60000} --bind dtend:l:{ahora + (minutos + 120) * 60000} --bind eventTimezone:s:America/Bogota", check=True)
    sh(f"pm grant {P} android.permission.READ_CALENDAR", check=True)


def ids():
    return {k: int(v) for k, v in re.findall(r'<int name="(hidden_widget_\w+)" value="(\d+)"', sh(f"cat {PREFS}"))}


def renglon():
    """La altura del primer texto del bloque, para tocar justo ahí."""
    for n in pantalla():
        y = list(map(int, re.findall(r"\d+", n.get("bounds"))))
        if n.get("text") and 30 * D // 160 < y[1] < 170 * D // 160 and P in n.get("package", ""): return (y[1] + y[3]) // 2
    return 64 * D // 160


def deslizar(veces=1, y=None):
    y = y or renglon(); time.sleep(1.5)
    for _ in range(veces): sh(f"input swipe {W * 9 // 10} {y} {W // 10} {y} 1200"); time.sleep(1.8)


def medidas():
    """Dónde queda cada texto del bloque, en dp. El título mide 26 si sale entero."""
    r = []
    for n in pantalla():
        y = list(map(int, re.findall(r"\d+", n.get("bounds"))))
        if n.get("text") and y[1] < 170 * D // 160: r.append(f"{n.get('text')[:18]}: {y[1] * 160 / D:.0f} a {y[3] * 160 / D:.0f}")
    print("medidas:", " | ".join(r))


GUION = PARTE.rstrip("0123456789")
exec(compile(open(f"{AQUI}/{GUION}.py").read(), GUION, "exec"))
print(f"\n===== FIN {API} {PARTE}: " + ("todo bien" if not fallas else f"{len(fallas)} fallas") + f" en {int(time.time() - T0)} s")
for f in fallas: print("FALLA:", f)
sys.exit(1 if fallas else 0)

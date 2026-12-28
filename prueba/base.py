"""Prende el launcher en un celular de prueba (emulador) y mira el buscador.

Uso: base.py <launcher.apk> <carpeta de apps de mentira> <parte> <ancho>x<alto>x<densidad>.
Las capturas salen en el registro.
"""
import os, re, subprocess, sys, time
import xml.etree.ElementTree as ET

APK, DOBLES, PARTE = sys.argv[1:4]
W, H, D = map(int, sys.argv[4].split("x"))
AQUI = os.path.dirname(os.path.abspath(__file__))
P = "app.lawnchair.debug"
PREFS = f"/data/data/{P}/shared_prefs/com.android.launcher3.prefs.xml"
fallas = []
dp = lambda v: int(v * D / 160)


def trabado():
    """Si adb no contesta, dice si se trabó el emulador entero o solo el launcher, y corta."""
    def c(x):
        try: return subprocess.run(x, shell=True, capture_output=True, timeout=20, text=True, errors="replace").stdout.strip()
        except subprocess.TimeoutExpired: return "sin respuesta"
    for x in ("uptime", "ps -eo pcpu,etime,stat,comm --sort=-pcpu | head -6", "free -m | head -2", "adb devices", "adb shell echo vivo", "adb emu avd status"):
        print("  ?", x, "->", c(x))
    if c("adb shell echo vivo") != "vivo":
        subprocess.run("adb kill-server; sleep 2; adb start-server; timeout 40 adb wait-for-device", shell=True, capture_output=True)
        v = c("adb shell echo vivo"); print("  ? después de reiniciar adb ->", v)
        if v != "vivo": print("FALLA: el emulador entero no responde"); os._exit(3)
        print(c("adb logcat -d -t 400 '*:W' | grep -i 'anr\\|watchdog\\|fatal\\|lawnchair\\|surfaceflinger\\|hwui' | tail -40"))


def adb(*a, check=False, bytes_=False, t=60):
    try:
        r = subprocess.run(["adb", *a], capture_output=True, timeout=t)
    except subprocess.TimeoutExpired:
        print("tardó demasiado:", " ".join(a)[:120]); trabado(); return b"" if bytes_ else ""
    if bytes_: return r.stdout
    out = (r.stdout + r.stderr).decode(errors="replace")
    if check: print("  $", " ".join(a)[:140], "->", out.strip()[:300])
    return out


def sh(c, **k): return adb("shell", c, **k)


API = int(sh("getprop ro.build.version.sdk").strip() or 0)


def achicar(f, nombre, ancho=360, caja=(0, 0, 1, 1)):
    r = subprocess.run(["java", f"{AQUI}/Achicar.java", f, f"{API}_{D}_{nombre}", str(ancho), *map(str, caja)], capture_output=True, text=True)
    print(r.stdout if r.returncode == 0 else "sin captura " + r.stderr[:300])


def foto(nombre, ancho=360, caja=(0, 0, 1, 1)):
    f = f"/tmp/{nombre}.png"
    open(f, "wb").write(adb("exec-out", "screencap", "-p", bytes_=True)); achicar(f, nombre, ancho, caja)


def cierres(donde):
    c = adb("logcat", "-b", "crash", "-d")
    if P in c:
        fallas.append(f"se cerró en {donde}")
        print(f"### CIERRE en {donde}\n" + c[:7000])
        print("carpetas:", sh(f"ls -ldZ /data/user/0/{P} /data/user/0/{P}/* 2>&1"), sh("logcat -d | grep -iE 'installd|createAppData|prepareAppData' | tail -15"))
    adb("logcat", "-b", "crash", "-c")
    w = [l for l in adb("logcat", "-d", "-v", "brief", "launcher_xiaomi:V", "ModelLoadedExtensions:V", "prueba:V", "*:S").splitlines() if l and "beginning of" not in l]
    if w: print(f"--- registro en {donde}\n" + "\n".join(w[:40]))
    adb("logcat", "-c")


def pantalla():
    for _ in range(3):
        sh("uiautomator dump /sdcard/u.xml >/dev/null 2>&1")
        x = adb("exec-out", "cat", "/sdcard/u.xml", bytes_=True).decode(errors="replace")
        try: return [n for n in ET.fromstring(x).iter("node")]
        except ET.ParseError: time.sleep(1)
    return []


def medidas(que):
    """Dónde queda cada cosa, en dp: izquierda, arriba, derecha, abajo."""
    if API < 30: return  # En Android 10 el lector de pantalla hace que se pierdan toques.
    print(f"medidas {que} (pantalla {W * 160 // D} x {H * 160 // D} dp):")
    for n in pantalla():
        t = n.get("text") or n.get("content-desc")
        if t and P in n.get("package", ""):
            b = [round(int(v) * 160 / D, 1) for v in re.findall(r"-?\d+", n.get("bounds"))]
            print(f"   {t[:34]:36}{b} {n.get('class').split('.')[-1]}")


def activa():
    r = [l.strip() for l in sh("dumpsys activity activities").splitlines() if "ResumedActivity" in l]
    return r[0][-120:] if r else "nada"



def comprobar(que, bien, detalle=""):
    print(("bien: " if bien else "FALLA: ") + que, detalle)
    if not bien: fallas.append(que)


def paso(nombre): print(f"\n===== {nombre} ({API}, {int(time.time() - T0)} s)", flush=True)


def inicio(t=2): sh("input keyevent HOME"); time.sleep(t)


def estado():
    r = re.findall(r"mState:\s*(\S+)", sh(f"dumpsys activity {P}/app.lawnchair.LawnchairLauncher"))
    return r[0] if r else "?"


def cajon(t=2.2):
    """Abre el cajón deslizando; si el celular virtual va muy lento, lo pide de otra forma."""
    for a, b, ms in ((72, 20, 350), (62, 15, 600), (80, 25, 180)):
        sh(f"input swipe {W // 2} {H * a // 100} {W // 2} {H * b // 100} {ms}"); time.sleep(t)
        e = estado()
        if "App" in e: return True
        print(f"deslizar {a}->{b} en {ms} ms: estado {e}")
    sh(f"am start -a android.intent.action.ALL_APPS -n {P}/app.lawnchair.LawnchairLauncher"); time.sleep(t)
    print("abierto de otra forma, estado", estado()); return False


def barra():
    """Toca la barra del buscador."""
    sh(f"input tap {W // 2} {alto_estado + dp(38)}"); time.sleep(1.6)


def borrar(n=30, t=.8): sh("input keyevent 123 " + "67 " * n); time.sleep(t)


def escribir(q, t=1.6):
    if q: sh(f"input text '{q.replace(' ', '%s')}'")
    time.sleep(t)


def buscar(q, t=1.6): borrar(); escribir(q, t)


def tira(nombre, orden, veces=7):
    """Capturas seguidas mientras se mueve algo, con el tiempo estirado."""
    sh("settings put global animator_duration_scale 6"); time.sleep(.3)
    sh(f"cd /data/local/tmp; rm -f t_*; ({orden} &) ; for i in $(seq 1 {veces}); do screencap -p t_$i.png; done", t=90)
    sh("settings put global animator_duration_scale 1")
    for i in range(1, veces + 1):
        adb("pull", f"/data/local/tmp/t_{i}.png", f"/tmp/t_{i}.png"); achicar(f"/tmp/t_{i}.png", f"{nombre}_{i}", 200)
    time.sleep(1)


def ajustar(**v):
    """Cambia ajustes del launcher y lo vuelve a arrancar."""
    x = sh(f"cat {PREFS}")
    if "<map" not in x: x = "<?xml version='1.0' encoding='utf-8' standalone='yes' ?>\n<map>\n</map>"
    x = x.replace("<map />", "<map>\n</map>")
    for k, e in v.items():
        x = re.sub(rf'\s*<\w+ name="{k}"[^>]*/>', "", x)
        x = x.replace("</map>", (f'<boolean name="{k}" value="{str(e).lower()}" />' if isinstance(e, bool) else f'<float name="{k}" value="{e}" />') + "\n</map>")
    open("/tmp/p.xml", "w").write(x)
    adb("push", "/tmp/p.xml", "/data/local/tmp/p.xml")
    sh(f"am force-stop {P}; cp /data/local/tmp/p.xml {PREFS}; chown $(stat -c %U:%G {PREFS.rsplit('/', 1)[0]}) {PREFS}; chmod 660 {PREFS}; restorecon {PREFS}; am force-stop {P}")
    time.sleep(1.5); ser_inicio(); inicio(6)


def ser_inicio():
    if API >= 29: sh(f"cmd role add-role-holder android.app.role.HOME {P}")
    sh(f"cmd package set-home-activity {P}/app.lawnchair.LawnchairLauncher")


def desenfoque(): return " | ".join(x.strip() for x in (sh("wm disable-blur"), sh("getprop ro.surface_flinger.supports_background_blur"), sh("settings get global disable_window_blurs")))


def fondo(que):
    """Cambia el fondo de pantalla."""
    sh(f"am start -W -n prueba.fondo/prueba.Fondo --es que {que}"); time.sleep(5); inicio(4)


T0 = time.time()
adb("root"); adb("wait-for-device"); time.sleep(2)
if API >= 31:
    print("desenfoque al prender:", desenfoque())
    if PARTE in ("fondos", "pestanas", "iconos") and sh("getprop ro.surface_flinger.supports_background_blur").strip() != "1":
        # Los celulares virtuales vienen sin desenfoque: se les pide y se reinicia el sistema.
        print(sh("setprop ro.surface_flinger.supports_background_blur 1; getprop ro.surface_flinger.supports_background_blur"))
        sh("setprop sys.boot_completed 0; stop; sleep 2; start"); time.sleep(8); adb("wait-for-device")
for _ in range(60):
    if all("not found" not in sh(f"service check {x}") for x in ("window", "package", "role", "activity")) and sh("getprop sys.boot_completed").strip() == "1": break
    time.sleep(2)
sh(f"settings put secure immersive_mode_confirmations confirmed; settings put secure show_ime_with_hard_keyboard 1; settings put system screen_off_timeout 1800000; svc power stayon true; input keyevent 82; wm size {W}x{H}; wm density {D}")
OSCURO = PARTE != "claro"
sh(f"cmd uimode night {'yes' if OSCURO else 'no'}")
if API >= 31:
    sh("""settings put secure theme_customization_overlay_packages '{"android.theme.customization.system_palette":"8E6BB0","android.theme.customization.accent_color":"8E6BB0","android.theme.customization.color_source":"preset","android.theme.customization.theme_style":"TONAL_SPOT"}'""")
# El cambio de idioma reinicia el sistema justo después de prender: se espera a que quede quieto.
quieto, antes = 0, ""
for _ in range(90):
    ahora = sh("pidof system_server").strip()
    listo = ahora and ahora == antes and sh("getprop sys.boot_completed").strip() == "1" and all("not found" not in sh(f"service check {x}") for x in ("window", "package", "role", "activity"))
    quieto, antes = quieto + 1 if listo else 0, ahora
    if quieto >= 12: break
    time.sleep(1.5)
print("sistema quieto:", quieto >= 12, antes)
print("celular:", sh("getprop ro.build.version.release; getprop ro.product.locale; wm size; wm density").split())
adb("logcat", "-b", "all", "-c")
for _ in range(40):  # Al cambiar de tamaño, el más nuevo a veces reinicia el sistema.
    if "package:" in sh("cmd package list packages android") and "not find" not in sh("service check window") + sh("cmd uimode night"): break
    time.sleep(3)
sh(f"wm size {W}x{H}; wm density {D}; cmd uimode night {'yes' if OSCURO else 'no'}")
print("celular:", sh("getprop ro.build.version.release; getprop ro.product.locale; wm size; wm density").split())
def poner(f):
    for _ in range(5):
        r = adb("install", "-r", f, t=180).strip()
        if "Success" in r: return True
        time.sleep(5)
    print("no se instaló", f, r[-200:]); return False
if not poner(APK): sys.exit("sin launcher no hay prueba")
from concurrent.futures import ThreadPoolExecutor
with ThreadPoolExecutor(4) as e: print("apps de mentira:", sum(e.map(poner, [f"{DOBLES}/{f}" for f in sorted(os.listdir(DOBLES)) if f.endswith(".apk")])))
for _ in range(20):
    ser_inicio(); inicio(3)
    if P in activa(): break
print("inicio:", activa(), estado()); time.sleep(5)
print("carpetas:", sh(f"ls -ld /data/user/0/{P} /data/user/0/{P}/* 2>&1"))
for _ in range(6):
    if P in activa(): break
    print("ahora está", activa()); cierres("prender"); ser_inicio(); inicio(5)
if P not in activa(): sys.exit("el launcher no quedó de inicio")
m = re.search(r"statusBars.*?frame=\[0,0\]\[\d+,(\d+)\]", sh("dumpsys window | grep -iE 'type=statusBars|ITYPE_STATUS_BAR'")) or re.search(r"mStableInsets?=\[\d+,(\d+)\]", sh("dumpsys window displays"))
alto_estado = int(m[1]) if m else dp(24)
print("barra de estado:", alto_estado, "px")
if API >= 31: print("desenfoque:", desenfoque())

exec(compile(open(f"{AQUI}/{PARTE}.py").read(), PARTE, "exec"))
cierres("final")
print(f"\n===== FIN {API} {PARTE}: " + ("todo bien" if not fallas else f"{len(fallas)} fallas") + f" en {int(time.time() - T0)} s")
for f in fallas: print("FALLA:", f)
sys.exit(1 if fallas else 0)

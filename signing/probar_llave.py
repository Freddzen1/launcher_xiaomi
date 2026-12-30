"""Pasa el launcher a una llave nueva en un celular emulado, con llaves de usar y tirar, y mira que no se pierda nada.

Uso: probar_llave.py <launcher-final.apk> <launcher-de-siempre.apk>
"""
import glob, hashlib, os, re, subprocess, sys, time
import xml.etree.ElementTree as ET

FINAL, SIEMPRE = sys.argv[1:3]
AQUI = os.path.dirname(os.path.abspath(__file__))
TOOLS = max(glob.glob(os.environ["ANDROID_HOME"] + "/build-tools/*"), key=lambda p: [int(n) for n in re.findall(r"\d+", os.path.basename(p))])
P = re.search(r"package: name='([^']+)'", subprocess.run([f"{TOOLS}/aapt2", "dump", "badging", FINAL], capture_output=True, text=True).stdout)[1]
fallas = []


def adb(*a, bytes_=False, t=90):
    try: r = subprocess.run(["adb", *a], capture_output=True, timeout=t)
    except subprocess.TimeoutExpired: return b"" if bytes_ else ""
    return r.stdout if bytes_ else (r.stdout + r.stderr).decode(errors="replace")


def sh(c): return adb("shell", c)


API = int(sh("getprop ro.build.version.sdk").strip() or 0)


def igual(que, hay, debe):
    print(f"{que}: {str(hay)[:300]}", flush=True)
    if hay != debe: fallas.append(que); print(f"!!! {que}: debía ser {str(debe)[:300]}")


def foto(nombre):
    d = adb("exec-out", "screencap", "-p", bytes_=True); os.makedirs("fotos", exist_ok=True); open(f"fotos/{API}_{nombre}.png", "wb").write(d)


def nodos():
    for _ in range(4):
        sh("rm -f /sdcard/u.xml; uiautomator dump /sdcard/u.xml >/dev/null 2>&1")
        try: return list(ET.fromstring(adb("exec-out", "cat", "/sdcard/u.xml", bytes_=True).decode(errors="replace")).iter("node"))
        except ET.ParseError: time.sleep(1.5)
    return []


def textos(): return [n.get("text") or n.get("content-desc") for n in nodos() if n.get("text") or n.get("content-desc")]
def centro(n): a, b, c, d = map(int, re.findall(r"\d+", n.get("bounds"))); return (a + c) // 2, (b + d) // 2


def inicio():
    """Lo que hay en su pantalla de inicio, como el launcher lo guarda."""
    r = {}
    for f in sh(f"ls /data/data/{P}/databases/").split():
        if re.fullmatch(r"launcher[\w.]*\.db", f):
            r[f] = sorted(l for l in sh(f"sqlite3 /data/data/{P}/databases/{f} 'select _id, title, intent, container, screen, cellX, cellY, spanX, spanY, itemType, appWidgetId from favorites'").splitlines() if l.strip())
    return r


def ajustes():
    """Cada ajuste, y una huella de los que van en otro formato."""
    r = {}
    for f in sh(f"ls /data/data/{P}/shared_prefs/").split():
        x = sh(f"cat /data/data/{P}/shared_prefs/{f}")
        try: r.update({f"{f}/{e.get('name')}": e.get("value") or e.text or ",".join(sorted(s.text or "" for s in e)) for e in ET.fromstring(x.strip().encode())})
        except ET.ParseError: r[f] = x
    for f in sh(f"find /data/data/{P}/files -name '*.preferences_pb'").split(): r[f] = hashlib.md5(adb("exec-out", "cat", f, bytes_=True)).hexdigest()
    return r


def alrededor():
    """Lo que Android le tiene dado."""
    listo = lambda s: sorted(set(re.findall(rf"{re.escape(P)}[\w./$]*", s)))
    return {
        "inicio del celular": P in sh("cmd package resolve-activity --brief -a android.intent.action.MAIN -c android.intent.category.HOME"),
        "accesibilidad": listo(sh("settings get secure enabled_accessibility_services")),
        "notificaciones": listo(sh("settings get secure enabled_notification_listeners")),
        "permisos": sorted(set(re.findall(r"(android\.permission\.\w+): granted=true", sh(f"dumpsys package {P}")))),
        "uid": re.findall(r"(?:userId|appId)=(\d+)", sh(f"dumpsys package {P}"))[:1],
    }


def firmar(entra, sale, llave):
    k = f"/tmp/{llave}.p12"
    if not os.path.exists(k): subprocess.run(["keytool", "-genkeypair", "-keystore", k, "-storetype", "PKCS12", "-storepass", "usar-y-tirar", "-alias", "luna", "-keyalg", "RSA", "-keysize", "4096", "-validity", "36500", "-dname", f"CN={llave}"], check=True, capture_output=True)
    r = subprocess.run([f"{AQUI}/firmar.sh", entra, sale], capture_output=True, text=True, env={**os.environ, "VIEJA": f"{AQUI}/debug.keystore", "VIEJA_CLAVE": "android", "NUEVA": k, "NUEVA_CLAVE": "usar-y-tirar"})
    print(f"firmar {os.path.basename(sale)}:", (r.stdout + r.stderr).strip().replace("\n", " | ")[-500:]); return sale


def pone(f):
    r = next((l for l in reversed(adb("install", "-r", f, t=240).splitlines()) if "Success" in l or "ailure" in l or "INSTALL_" in l), "sin respuesta"); print("  instalar", os.path.basename(f), "→", r[:200], flush=True); return "Success" in r


# Al cambiar de idioma, el emulador reinicia el sistema un rato después de prender.
for _ in range(20):
    s = sh("pidof system_server").strip(); ok = pone(FINAL); time.sleep(12)
    if ok and s and s == sh("pidof system_server").strip(): break
print(adb("root").strip()); time.sleep(5); adb("wait-for-device")
for x in re.findall(r"android\.permission\.\w+", sh(f"dumpsys package {P} | sed -n '/requested permissions/,/install permissions/p'")): sh(f"pm grant {P} {x} 2>/dev/null")
print("de inicio:", sh(f"cmd role add-role-holder --user 0 android.app.role.HOME {P}").strip() or "listo")
servicio = re.search(rf"{re.escape(P)}/[\w.]*PocoOverlayService", sh(f"dumpsys package {P}")); oye = next((m for m in re.findall(rf"{re.escape(P)}/[\w.]*Notification[\w.]*", sh(f"dumpsys package {P}"))), None); print("servicios:", servicio and servicio[0], oye)
if oye: sh(f"cmd notification allow_listener {oye}")
sh("input keyevent HOME"); time.sleep(12); foto("1_inicio"); print(textos()[:40])

# Algo suyo en la pantalla: una app arrastrada desde el cajón.
antes = inicio(); sh("input swipe 540 1700 540 500 250"); time.sleep(4); foto("2_cajon")
apps = [n for n in nodos() if n.get("long-clickable") == "true" and n.get("text") and 500 < centro(n)[1] < 2100]; print("en el cajón:", [n.get("text") for n in apps][:20])
if apps:
    x, y = centro(apps[len(apps) // 2]); sh(f"input draganddrop {x} {y} 540 1250 3000"); time.sleep(4); sh("input keyevent HOME"); time.sleep(3)
foto("3_con_lo_suyo"); mio = inicio(); print("filas antes y después de arrastrar:", {k: (len(antes.get(k, [])), len(v)) for k, v in mio.items()})
# Y un ajuste cambiado.
print(sh(f"am start -W -n {P}/app.lawnchair.ui.preferences.PreferenceActivity").strip().replace("\n", " | ")[-160:]); time.sleep(6); print(textos()[:30]); uno = ajustes()
for parte in ("General", "Home screen", "Pantalla de inicio", "Inicio"):
    n = next((n for n in nodos() if n.get("text") == parte), None)
    if n is not None: x, y = centro(n); sh(f"input tap {x} {y}"); time.sleep(3); print(f"en {parte}:", textos()[:25]); break
for n in [n for n in nodos() if n.get("checkable") == "true"][:2]: x, y = centro(n); sh(f"input tap {x} {y}"); time.sleep(1.5)
foto("4_ajuste"); sh("input keyevent HOME"); time.sleep(3); dos = ajustes(); tocados = [k for k in dos if dos[k] != uno.get(k)]; igual(f"ajustes cambiados a mano, de {len(dos)}: {tocados}", bool(tocados), True)
# El modo encima de POCO, prendido.
if servicio: sh(f"settings put secure enabled_accessibility_services {servicio[0]}; settings put secure accessibility_enabled 1"); time.sleep(4); sh("input keyevent HOME"); time.sleep(5)

mio, dos, tiene = inicio(), ajustes(), alrededor(); print("tiene:", tiene); foto("5_antes"); igual("es el inicio del celular", tiene["inicio del celular"], True); igual("y no se movió nada de lo cambiado", [k for k in tocados if dos.get(k) == uno.get(k)], [])
igual("hay algo en el inicio", any(mio.values()), True)
nueva = firmar(FINAL, "/tmp/final_nueva.apk", "nueva"); igual("la nueva entra encima", pone(nueva), True); time.sleep(10); sh("input keyevent HOME"); time.sleep(10); foto("6_despues"); print(textos()[:40])
igual("su pantalla de inicio sigue igual", inicio(), mio)
ahora = ajustes(); print("ajustes que se movieron solos:", {k: (str(v)[:40], str(ahora.get(k))[:40]) for k, v in dos.items() if ahora.get(k) != v}); igual("no se perdió ningún ajuste", [k for k in dos if k not in ahora], []); igual("ni cambiaron los suyos", [k for k in tocados if ahora.get(k) != dos.get(k) and "last_seen" not in k], [])
igual("Android le sigue dando lo mismo", alrededor(), tiene)
igual("sigue adelante", P in sh("dumpsys activity activities | grep -E 'topResumedActivity|mResumedActivity'"), True)
igual("la de siempre ya no entra", pone(FINAL), False)
igual("ni una inventada con el permiso de la vieja", pone(firmar(FINAL, "/tmp/falsa.apk", "de_un_ladron")), False)
igual("el otro APK, con la nueva, sí", pone(firmar(SIEMPRE, "/tmp/siempre_nueva.apk", "nueva")), True); time.sleep(8); sh("input keyevent HOME"); time.sleep(8); foto("7_el_otro"); igual("con el otro también sigue todo", inicio(), mio)
c = [l for l in adb("logcat", "-b", "crash", "-d").splitlines() if P in l][:5]; igual("sin cierres", c, [])
print("\n=== " + ("todo bien" if not fallas else "fallas: " + "; ".join(fallas))); sys.exit(1 if fallas else 0)

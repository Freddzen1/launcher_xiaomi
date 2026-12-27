"""El tocadiscos: que pause, que gire solo cuando se ve, y lo que cuesta."""
KINDS = ["route", "torch", "calendar", "rain", "music", "greeting", "battery", "notices", "traffic", "google"]
CUENTAS = ["weather", "whatsapp", "telegram", "outlook", "gmail", "twitter", "calls", "sms", "sun", "alarm"]
dp = lambda v: int(v * D / 160)


def caso(tarjetas, cuentas):
    v = {**{f"on_{k}": k in tarjetas for k in KINDS}, **{f"on_{k}": k in cuentas for k in CUENTAS}}
    guardar(design="EXPRESSIVE", user_name="", gmail_account="prueba@example.com", **{**v, **ids(), **CIUDAD})


def disco():
    """El centro del disco, según lo que Android dice que hay en pantalla."""
    for n in pantalla():
        if "Vuelo nocturno" in (n.get("content-desc") or "") and P in n.get("package", ""):
            a = list(map(int, re.findall(r"\d+", n.get("bounds")))); print("disco:", [round(v * 160 / D) for v in a], "se toca:", n.get("clickable")); return (a[0] + a[2]) // 2, (a[1] + a[3]) // 2
    fallas.append("no encontré el disco"); return dp(120), dp(110)


def suena():
    s = sh("dumpsys media_session | grep -m1 'state=PlaybackState'"); return "state=3" in s or "PLAYING" in s


def hilos(pid):
    r = {}
    for l in sh(f"cat /proc/{pid}/task/*/stat 2>/dev/null").splitlines():
        m = re.match(r"\d+ \((.*)\) \S (.*)", l)
        if m: v = m[2].split(); r[m[1]] = r.get(m[1], 0) + int(v[10]) + int(v[11])
    return r


def cuadros(que, seg=10, con_hilos=False):
    """Cuadros que dibuja el launcher y lo que usa del procesador, en [seg] segundos."""
    pid = sh(f"pidof {P}").split()[0]; tic = int(sh("getconf CLK_TCK").strip() or 100)
    cpu = lambda: sum(map(int, sh(f"cat /proc/{pid}/stat").rsplit(")", 1)[1].split()[11:13]))
    n0 = hilos(pid) if con_hilos else {}; sh(f"dumpsys gfxinfo {P} reset >/dev/null"); a = cpu(); t = time.time(); time.sleep(seg); b = cpu(); t = time.time() - t
    n = hilos(pid) if con_hilos else {}
    f = int((re.findall(r"Total frames rendered: (\d+)", sh(f"dumpsys gfxinfo {P}")) or ["-1"])[0])
    r = f / t, 100 * (b - a) / tic / t; print(f"MEDIDA {que}: {r[0]:.1f} cuadros por segundo, {r[1]:.1f} % de un núcleo")
    if n: print("  por hilo:", ", ".join(f"{k} {100 * (v - n0.get(k, 0)) / tic / t:.1f} %" for k, v in sorted(n.items(), key=lambda e: n0.get(e[0], 0) - e[1])[:6]))
    if con_hilos: print("  ", " ".join(l.strip() for l in sh(f"dumpsys gfxinfo {P}").splitlines() if re.search("percentile|Janky frames:", l)))
    return r


def quieto(que, limite=1.5):
    f = cuadros(que, 6)[0]
    if f > limite: fallas.append(f"{que}: sigue dibujando ({f:.1f} cuadros por segundo)")


instalar(); apps(); sh(f"appwidget grantbind --package {P} --user 0")
orden("com.whatsapp", "avisos", 2); orden("com.twitter.android", "avisos", 5); orden("com.twitter.android", "fondo")
inicio(6); inicio(3); print("widgets escondidos:", ids()); cierres("arranque")

paso("1. Empieza a sonar cuando se ve otra página")
caso(["greeting", "music"], ["weather", "whatsapp", "twitter"]); inicio(3); arriba("1_antes"); deslizar(1); arriba("1_otra_pagina")
orden("prueba.musica", "musica", t="Vuelo nocturno"); time.sleep(2); arriba("1_suena")
x, y = disco()

paso("2. Gira y pausa")
for i in range(3): arriba(f"2_gira_{i + 1}")
con = cuadros("sonando, con el disco a la vista", 20, True)
if not 10 < con[0] < 32: fallas.append(f"el disco va a {con[0]:.1f} cuadros por segundo")
sh(f"input tap {x} {y}"); time.sleep(2.5); print("¿suena?", suena()); arriba("2_pausa")
if suena(): fallas.append("tocar el disco no pausó")
sin = cuadros("en pausa", 20)
if sin[0] > 1.5: fallas.append("en pausa sigue dibujando")
print(f"MEDIDA el giro cuesta {con[1] - sin[1]:.1f} % de un núcleo")
b = x - dp(16), y + dp(16); sh(f"input tap {b[0]} {b[1]}"); time.sleep(2.5); print("¿suena?", suena()); arriba("2_sigue")
if not suena(): fallas.append("tocar el botón no siguió")

paso("3. Quieto cuando no se ve")
deslizar(1); arriba("3_otra_pagina"); quieto("sonando, en la otra página del vistazo")
sh(f"input swipe {W // 10} {y} {W * 9 // 10} {y} 1200"); time.sleep(2); arriba("3_vuelve"); v = cuadros("otra vez a la vista", 5)
if v[0] < 10: fallas.append("no volvió a girar al regresar a su página")
for _ in range(4):
    sh(f"input swipe {W // 2} {H * 60 // 100} {W // 2} {H * 12 // 100} 350"); time.sleep(3)
    if any("apps_list_view" in (n.get("resource-id") or "") for n in pantalla()): break
foto("3_cajon", ancho=300); quieto("sonando, con el cajón abierto", 3)
inicio(3); v = cuadros("al cerrar el cajón", 5)
if v[0] < 10: fallas.append("no volvió a girar al cerrar el cajón")
ajustes(4); sh("am start -a android.settings.SETTINGS"); time.sleep(4); quieto("sonando, con otra app encima")
inicio(3); v = cuadros("al volver de otra app", 5)
if v[0] < 10: fallas.append("no volvió a girar al volver de otra app")
sh("svc power stayon false; input keyevent SLEEP"); time.sleep(4); quieto("sonando, con la pantalla apagada")
sh("input keyevent WAKEUP; wm dismiss-keyguard"); time.sleep(4); v = cuadros("al encender la pantalla", 5); arriba("3_enciende")
if v[0] < 10: fallas.append("no volvió a girar al encender la pantalla")
sh("svc power stayon true")

paso("4. Sin animaciones y en ahorro de batería")
sh("settings put global animator_duration_scale 0"); time.sleep(2); quieto("sin animaciones"); arriba("4_sin_animaciones")
sh("settings put global animator_duration_scale 1"); time.sleep(1)
sh("dumpsys battery unplug; settings put global low_power 1"); time.sleep(2); inicio(2); ajustes(3); inicio(3); print("ahorro:", sh("settings get global low_power").strip()); quieto("en ahorro de batería")
sh("settings put global low_power 0; dumpsys battery reset"); time.sleep(2); ajustes(3); inicio(3)

paso("5. Otra canción, mantener presionado, la fecha")
orden("prueba.musica", "musica", t="Vuelo nocturno 2"); time.sleep(2); arriba("5_otra_cancion")
sh(f"input swipe {x} {y} {x} {y} 900"); time.sleep(2); foto("5_presionado", ancho=300); print(textos()[:12]); print("¿suena?", suena())
if not suena(): fallas.append("mantener presionado pausó la música")
sh("input keyevent BACK"); time.sleep(1)
caso(["greeting", "music", "calendar"], ["weather", "whatsapp", "twitter"]); arriba("5_sin_permiso_calendario"); evento(25); caso(["greeting", "music", "calendar"], ["weather", "whatsapp", "twitter"]); arriba("5_clase_y_disco"); deslizar(1); arriba("5_clase_y_disco_2")
orden("prueba.musica", "pausa", t="Vuelo nocturno"); time.sleep(2); arriba("5_pausa")
orden("prueba.musica", "nada"); time.sleep(3); arriba("5_se_acaba"); cierres("música")
sh(f"input tap {dp(40)} {renglon()}"); time.sleep(4); r = sh("dumpsys activity activities | grep -m1 -iE 'ResumedActivity'").strip(); print("al tocar la fecha:", r)
if P in r: fallas.append("tocar la fecha no abrió nada")
inicio(3)

paso("6. Ajustes")
ajustes(5); foto("6_ajustes", ancho=400); print(textos())
if tocar("Datitos", 2, exacto=True): foto("6_datitos", ancho=400); print(textos())
cierres("ajustes")

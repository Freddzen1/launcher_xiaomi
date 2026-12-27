"""La galleta del calendario: cuándo sale, el cuadrito, con música, con otras cosas encima y al acabarse."""
KINDS = ["route", "torch", "calendar", "rain", "music", "greeting", "battery", "notices", "traffic", "google"]
CUENTAS = ["weather", "whatsapp", "telegram", "outlook", "gmail", "twitter", "calls", "sms", "sun", "alarm"]
CAL = "content://com.android.calendar"
dp = lambda v: int(v * D / 160)
LEJOS = lambda: (W // 2, H * 62 // 100)


def ahora(): return int(sh("date +%s").strip())
def velocidad(v): sh(f"settings put global animator_duration_scale {v}"); time.sleep(1)


def caso(d="EXPRESSIVE", tarjetas=("calendar",), cuentas=("weather", "whatsapp", "twitter"), **mas):
    v = {**{f"on_{k}": k in tarjetas for k in KINDS}, **{f"on_{k}": k in cuentas for k in CUENTAS}}
    guardar(design=d, user_name="", gmail_account="prueba@example.com", **{**v, **ids(), **CIUDAD, **mas})


def calendario():
    sh(f'content insert --uri "{CAL}/calendars?caller_is_syncadapter=true&account_name=p&account_type=LOCAL" --bind account_name:s:p --bind account_type:s:LOCAL --bind name:s:p --bind calendar_displayName:s:p --bind calendar_access_level:i:700 --bind ownerAccount:s:p --bind visible:i:1 --bind sync_events:i:1')
    return (re.findall(r"_id=(\d+)", sh(f"content query --uri {CAL}/calendars --projection _id:name")) or ["1"])[-1]


def borrar():
    for u in (f"{CAL}/events?caller_is_syncadapter=true&account_name=p&account_type=LOCAL", f"{CAL}/events"):
        r = sh(f"content delete --uri '{u}' --where '_id>0'").strip()
        if r: print("borrar:", r[:300])
    q = sh(f"content query --uri {CAL}/events --projection _id:title:deleted --where deleted=0").strip()
    if "Row" in q: print("quedan eventos:", q[:300])
    time.sleep(3)


def crear(titulo, falta, lugar=None, dura=120, todo=False, espera_=3):
    """[falta]: segundos para que empiece."""
    t = ahora() + falta; t -= t % 60
    if todo: t = t // 86400 * 86400
    # Con espacios adentro, adb pasa todo por la consola del celular.
    q = lambda s: "'" + (s.replace(":", "\\:") if API >= 33 else s) + "'"
    print("evento:", titulo, falta, sh(f"content insert --uri {CAL}/events --bind calendar_id:i:{CALENDARIO} --bind title:s:{q(titulo)} --bind dtstart:l:{t}000 --bind dtend:l:{t + (86400 if todo else dura * 60)}000 --bind eventTimezone:s:{'UTC' if todo else 'America/Bogota'}"
                                     + (f" --bind eventLocation:s:{q(lugar)}" if lugar else "") + (" --bind allDay:i:1" if todo else "")).strip()[:200])
    time.sleep(espera_)


def galleta():
    """El centro de la galleta del evento y lo que dice."""
    for n in pantalla():
        d = n.get("content-desc") or ""
        if P in n.get("package", "") and n.get("clickable") == "true" and re.search(r" en \d+ min$| en 1 hora$|, ahora$", d):
            a = list(map(int, re.findall(r"\d+", n.get("bounds")))); return (a[0] + a[2]) // 2 - dp(3), (a[1] + a[3]) // 2 - dp(3), d
    return None


def cuadro():
    """El cuadrito abierto: su texto y su caja en dp."""
    for n in pantalla():
        d = n.get("content-desc") or ""
        if P in n.get("package", "") and re.search(r"En \d+ min,|Ya empezó", d): return d, [round(int(v) * 160 / D) for v in re.findall(r"\d+", n.get("bounds"))]
    return None


def abre(que, *frases):
    g = galleta()
    if not g: fallas.append(f"{que}: no está la galleta: {textos(dp(190))}"); return None
    sh(f"input tap {g[0]} {g[1]}"); time.sleep(1.5); c = cuadro(); print(que, "| galleta:", g[2], "| cuadro:", c)
    if not c: fallas.append(f"{que}: no se abrió"); return g
    for f in frases:
        if f not in c[0]: fallas.append(f"{que}: al cuadro le falta «{f}»: {c[0]}")
    if c[1][2] > W * 160 / D: fallas.append(f"{que}: el cuadro se sale: {c[1]}")
    return g


def cerrado(que, galleta_=True):
    time.sleep(1.2); c, g = cuadro(), galleta(); print(que, "| cuadro:", c, "| galleta:", g and g[2])
    if c: fallas.append(f"{que}: sigue abierto")
    if galleta_ and not g: fallas.append(f"{que}: no volvió la galleta")


def rafaga(nombre, cuantas, antes="true"):
    sh("rm -f /data/local/tmp/r*.png"); sh(antes + "; for i in $(seq 1 %d); do screencap -p /data/local/tmp/r$i.png; done" % cuantas, t=120)
    for i in range(1, cuantas + 1):
        f = f"/tmp/{API}_{nombre}_{i}.png"; adb("pull", f"/data/local/tmp/r{i}.png", f)
        r = subprocess.run(["java", f"{AQUI}/Achicar.java", f, f"{API}_{nombre}_{i}", "480", "0", "0", "1", str(230 * D / 160 / H)], capture_output=True, text=True)
        print(r.stdout if r.returncode == 0 else "sin captura " + r.stderr[:300])


def arriba2(nombre): foto(nombre, (0, 0, 1, 250 * D / 160 / H), 640)
def fuera(): x, y = LEJOS(); sh(f"input tap {x} {y}")


instalar(); apps(); sh(f"appwidget grantbind --package {P} --user 0"); sh("settings put global auto_time 0")
orden("com.whatsapp", "avisos", 2); orden("com.twitter.android", "avisos", 5); orden("com.twitter.android", "fondo")
CALENDARIO = calendario(); borrar(); inicio(4); cierres("arranque")

paso("1. Sin permiso, y lo que no es un evento con hora")
crear("Calculo", 35 * 60, "Aula virtual"); caso(); print("sin permiso:", textos(dp(190)))
if galleta(): fallas.append("salió sin permiso")
arriba2("1_sin_permiso"); sh(f"pm grant {P} android.permission.READ_CALENDAR", check=True); borrar()
crear("Entrega de Algoritmos", 3600, todo=True); caso(); arriba2("1_todo_el_dia")
if galleta(): fallas.append("salió una entrega de todo el día")
borrar(); cierres("sin permiso")

paso("2. Se acerca, con el inicio abierto")
crear("Calculo", 61 * 60 + 65, "Aula virtual"); print("a más de una hora:", galleta())
if galleta(): fallas.append("salió antes de tiempo")
t = time.time()
while not galleta() and time.time() - t < 150: time.sleep(3)
print("salió:", galleta(), f"a los {time.time() - t:.0f} s"); arriba2("2_sale"); print(textos(dp(190)))
if not galleta(): fallas.append("no salió al acercarse")
borrar(); time.sleep(3); arriba2("2_borrado")
if galleta(): fallas.append("se borró el evento y la galleta sigue")

paso("3. Abrir y cerrar")
crear("Calculo", 35 * 60, "Aula virtual"); arriba2("3_cerrada"); foto("3_pantalla", ancho=440); medidas()
g = abre("tocar", "Calculo", "Aula virtual"); arriba2("3_abierta"); foto("3_pantalla_abierta", ancho=440); fuera(); cerrado("tocar afuera"); arriba2("3_cerrada_otra_vez")
abre("otra vez"); sh("input keyevent BACK"); cerrado("atrás")
abre("otra vez"); inicio(1); cerrado("botón de inicio")
abre("otra vez"); sh(f"input swipe {W * 6 // 10} {H * 6 // 10} {W * 6 // 10} {H // 10} 200"); time.sleep(1); foto("3_deslizar_afuera", ancho=240); cerrado("deslizar afuera")
abre("otra vez"); sh(f"input swipe {W * 9 // 10} {H * 6 // 10} {W // 10} {H * 6 // 10} 300"); cerrado("deslizar de lado")
g = abre("abrir el evento"); c = cuadro()
if g and c:
    print("quién abre eventos:", sh("cmd package resolve-activity --brief -a android.intent.action.VIEW -d content://com.android.calendar/events/1 -t vnd.android.cursor.item/event").split()[-1:])
    sh(f"input tap {dp((c[1][0] + c[1][2]) // 2)} {dp((c[1][1] + c[1][3]) // 2)}"); time.sleep(5); print("arranca:", *[l[-260:] for l in adb("logcat", "-d", "-v", "brief", "ActivityTaskManager:I", "ActivityManager:I", "*:S").splitlines() if "START" in l and "calendar" in l], sep="\n  "); r = sh("dumpsys activity activities | grep -m1 -iE 'ResumedActivity'").strip(); print("al tocar el cuadro:", r); foto("3_evento", ancho=300)
    if P in r: fallas.append("tocar el cuadro no abrió el evento")
inicio(3); cerrado("volver del calendario"); cierres("abrir y cerrar")

paso("4. La pantalla apagada, otra app y girar")
abre("antes de apagar"); sh("svc power stayon false; input keyevent SLEEP"); time.sleep(3); sh("input keyevent WAKEUP; wm dismiss-keyguard; svc power stayon true"); time.sleep(3); arriba2("4_enciende"); print("al encender:", cuadro())
if cuadro(): fuera()
cerrado("después de encender")
abre("antes de otra app"); sh("am start -a android.settings.SETTINGS"); time.sleep(3); inicio(3); cerrado("volver de otra app")
abre("antes de girar"); sh("settings put system accelerometer_rotation 0; settings put system user_rotation 1"); time.sleep(4); foto("4_girado", ancho=400); sh("settings put system user_rotation 0"); time.sleep(4); print("al girar:", cuadro())
if cuadro(): fuera()
cerrado("después de girar"); cierres("pantalla y giro")

paso("5. En cámara lenta y sin animaciones")
g = galleta(); velocidad(8)
if g: rafaga("5_abre", 7, f"input tap {g[0]} {g[1]}"); time.sleep(4); rafaga("5_cierra", 5, "input tap %d %d" % LEJOS()); time.sleep(4)
velocidad(0); abre("sin animaciones"); arriba2("5_sin_animaciones"); fuera(); cerrado("sin animaciones"); velocidad(1); cierres("animaciones")

paso("6. Con música")
caso(tarjetas=("calendar", "music")); arriba2("6_antes"); velocidad(8); orden("prueba.musica", "musica", t="Vuelo nocturno"); rafaga("6_llega_la_musica", 6); time.sleep(6); velocidad(1); time.sleep(2); arriba2("6_musica"); print(textos(dp(190)))
g = galleta()
if not g or g[0] > dp(75): fallas.append(f"con música, la galleta no está de primera: {g}")
abre("con música", "Calculo"); arriba2("6_abierta"); fuera(); cerrado("con música"); arriba2("6_cerrada")
deslizar(1); arriba2("6_pagina_2"); t = textos(dp(190)); print(t)
if "°" not in " ".join(t): fallas.append("el clima no está en la página 2")
sh(f"input swipe {W // 10} {renglon()} {W * 9 // 10} {renglon()} 1200"); time.sleep(2); orden("prueba.musica", "nada"); time.sleep(3); arriba2("6_se_acaba"); cierres("música")

paso("7. Nombre largo, sin lugar, con un enlace, letra grande")
caso(); borrar(); crear("Sustentacion del proyecto final de Algoritmos y Estructuras", 20 * 60, "https://zoom.us/j/123456?pwd=abc"); abre("nombre largo", "zoom.us"); arriba2("7_largo"); fuera(); time.sleep(1)
borrar(); crear("Clase: algoritmos", 9 * 60); arriba2("7_nueve"); abre("sin lugar", "Algoritmos"); arriba2("7_sin_lugar"); fuera(); time.sleep(1)
sh("settings put system font_scale 1.3"); time.sleep(4); caso(); arriba2("7_letra_grande_cerrada"); abre("letra grande"); arriba2("7_letra_grande"); fuera(); time.sleep(1); sh("settings put system font_scale 1.0"); time.sleep(4); cierres("nombres")

paso("8. Empieza con el cuadro abierto, y se va a los 10 minutos")
borrar(); caso(); crear("Calculo", 179, "Aula virtual"); arriba2("8_un_minuto"); g = abre("a punto de empezar"); t = time.time()
while time.time() - t < 200 and "Ya empezó" not in str(cuadro()): time.sleep(3)
c = cuadro(); print("al empezar:", c); arriba2("8_empieza")
if not c or "Ya empezó" not in c[0]: fallas.append(f"al empezar no dice que ya empezó: {c}")
fuera(); cerrado("ya empezó"); arriba2("8_ya"); abre("ya empezó", "Ya empezó"); sh(f"date @{ahora() + 660} >/dev/null"); t = time.time()
while (cuadro() or galleta()) and time.time() - t < 75: time.sleep(3)
print("a los 10 minutos:", cuadro(), galleta(), f"{time.time() - t:.0f} s"); arriba2("8_se_va")
if cuadro() or galleta(): fallas.append("no se fue a los 10 minutos")
cierres("empieza")

paso("9. El Clásico sigue igual, y los ajustes")
borrar(); crear("Calculo", 30 * 60, "Aula virtual"); caso("CLASSIC"); espera("clásico", "Calculo en"); arriba2("9_clasico"); caso(); ajustes(4)
if tocar("Datitos", 2, exacto=True): sh(f"input swipe {W // 2} {H * 70 // 100} {W // 2} {H * 50 // 100} 400"); time.sleep(1.5); foto("9_datitos", ancho=400); print(textos())
cierres("ajustes")

paso("10. Atrás en el cajón y en un menú")
def cajon(): return any("apps_list_view" in (n.get("resource-id") or "") for n in pantalla())
inicio(2)
for _ in range(4):
    sh(f"input swipe {W // 2} {H * 60 // 100} {W // 2} {H * 12 // 100} 350"); time.sleep(3)
    if cajon(): break
print("cajón abierto:", cajon()); foto("10_cajon", ancho=300); sh("input keyevent BACK"); time.sleep(3); print("después de atrás:", cajon()); foto("10_cajon_atras", ancho=300)
if cajon(): fallas.append("atrás no cierra el cajón")
inicio(2); sh(f"input swipe {W // 2} {H // 2} {W // 2} {H // 2} 900"); time.sleep(2); a = textos(); foto("10_menu", ancho=300); sh("input keyevent BACK"); time.sleep(2); b = textos(); print("menú:", a, "->", b)
if a == b: fallas.append("atrás no cierra el menú")
cierres("atrás")

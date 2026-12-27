"""La línea de arriba: el saludo dura 30 minutos, con el inicio abierto, y vuelve en la siguiente parte del día."""
import calendar
KINDS = ["route", "torch", "calendar", "rain", "music", "greeting", "battery", "notices", "traffic", "google"]
CUENTAS = ["weather", "whatsapp", "telegram", "outlook", "gmail", "twitter", "calls", "sms", "sun", "alarm"]
FECHA = re.compile(r"\b\d{1,2}\b.*\bdic\b|\bdic\b.*\b\d{1,2}\b", re.I)
DIA = "2026-12-28"


def reloj(hora, dia=DIA):
    """Cambia la hora del celular; el inicio sigue abierto."""
    t = calendar.timegm(time.strptime(f"{dia} {hora}", "%Y-%m-%d %H:%M:%S")) + 5 * 3600
    sh(f"date @{t} >/dev/null"); print("reloj:", ahora())


def ahora(): return sh("date '+%m-%d %H:%M:%S'").strip()


def linea():
    t = textos(170 * D // 160); r = [x for x in t if x.startswith("Buen") or FECHA.search(x) and not x.startswith("«")]
    if len(r) > 1: fallas.append(f"salen dos líneas: {r}")
    return r[0] if r else ""


def es(que, saludo, espera_=75):
    """Espera a que salga el saludo, o la fecha si es None."""
    t = time.time(); s = ""
    while time.time() - t < espera_:
        s = linea()
        if (s.startswith(saludo) if saludo else FECHA.search(s) is not None): break
        time.sleep(2)
    else: fallas.append(f"{que}: quería {saludo or 'la fecha'} y sale «{s}»")
    print(f"{que}: «{s}» a las {ahora()}, tardó {time.time() - t:.0f} s")


def sigue(que, saludo, cuanto):
    """No cambia en ese rato, y pasa al menos un minuto en punto."""
    time.sleep(cuanto); s = linea(); ok = s.startswith(saludo) if saludo else FECHA.search(s) is not None
    print(f"{que}: «{s}» a las {ahora()}", "bien" if ok else "MAL")
    if not ok: fallas.append(f"{que}: sale «{s}»")


def caso(d="EXPRESSIVE", tarjetas=("greeting",), cuentas=("weather", "whatsapp"), nombre="Prueba", **mas):
    v = {**{f"on_{k}": k in tarjetas for k in KINDS}, **{f"on_{k}": k in cuentas for k in CUENTAS}}
    guardar(design=d, user_name=nombre, gmail_account="prueba@example.com", **{**v, **ids(), **CIUDAD, **mas})


def guardado(): return re.findall(r'name="greeted">([^<]*)', sh(f"cat {PREFS}")) + re.findall(r'greeted_at" value="(\d+)', sh(f"cat {PREFS}"))
def velocidad(v): sh(f"settings put global animator_duration_scale {v}"); time.sleep(1)


def rafaga(nombre, cuantas):
    sh("rm -f /data/local/tmp/r*.png"); print(sh("for i in $(seq 1 %d); do screencap -p /data/local/tmp/r$i.png; date +%%M:%%S; done" % cuantas, t=120).split())
    for i in range(1, cuantas + 1):
        f = f"/tmp/{API}_{nombre}_{i}.png"; adb("pull", f"/data/local/tmp/r{i}.png", f)
        r = subprocess.run(["java", f"{AQUI}/Achicar.java", f, f"{API}_{nombre}_{i}", "480", "0", "0", "1", str(130 * D / 160 / H)], capture_output=True, text=True)
        print(r.stdout if r.returncode == 0 else "sin captura " + r.stderr[:300])


def dormir(): sh("svc power stayon false; input keyevent SLEEP"); time.sleep(3); print("pantalla:", sh("dumpsys power | grep -m1 mWakefulness=").strip())
def despertar(): sh("input keyevent WAKEUP; wm dismiss-keyguard; svc power stayon true"); time.sleep(3)


instalar(); apps(); sh(f"appwidget grantbind --package {P} --user 0"); sh("settings put global auto_time 0")
orden("com.whatsapp", "avisos", 2); inicio(4); cierres("arranque")

paso("1. En la mañana, con el inicio abierto todo el rato")
reloj("09:10:00"); caso(); es("al abrir", "Buenos días, Prueba", 5); arriba("1_saludo"); foto("1_pantalla", ancho=400); medidas(); print(guardado())
reloj("09:38:30"); sigue("a los 29 minutos", "Buenos días", 64); arriba("1_a_los_29")
velocidad(20)
# Cambia al empezar el minuto que sigue a los 30.
desde = int(guardado()[1]) // 1000 + 1800; cambio = (desde + 59) // 60 * 60
while int(sh("date +%s").strip()) < cambio - 1: time.sleep(0.3)
print("tocaba desde", sh(f"date -d @{desde} +%H:%M:%S").strip(), "y son las", ahora())
rafaga("1_cambio", 7); time.sleep(9); velocidad(1)
es("a los 30 minutos", None, 5); arriba("1_fecha"); foto("1_pantalla_fecha", ancho=400); medidas(); cierres("mañana")
reloj("11:58:30"); sigue("antes del mediodía", None, 62)

paso("2. En la tarde, con el inicio abierto")
es("al mediodía", "Buenas tardes, Prueba"); arriba("2_saludo"); print(guardado())
ajustes(3); inicio(3); es("al volver de otra app", "Buenas tardes", 4)
reloj("12:29:00"); sigue("a los 29 minutos", "Buenas tardes", 1); reloj("12:33:00"); es("a los 30 minutos", None); arriba("2_fecha")
guardado_ = guardado(); ajustes(3); inicio(3); es("al volver de otra app", None, 4)
if guardado() != guardado_: fallas.append("volvió a contar el saludo de la tarde")

paso("3. En la noche, con la pantalla apagada al empezar")
dormir(); antes = guardado(); reloj("19:20:00"); time.sleep(65); print("guardado:", antes, guardado())
if guardado() != antes: fallas.append("saludó con la pantalla apagada")
despertar(); es("al encender", "Buenas noches, Prueba", 8); arriba("3_enciende"); print(guardado())
reloj("19:48:00"); sigue("sigue", "Buenas noches", 62); reloj("19:53:00"); es("a los 30 minutos", None); arriba("3_fecha")
reloj("00:30:00", "2026-12-29"); sigue("pasada la medianoche no repite", None, 64); s = linea()
if "29" not in s: fallas.append(f"la fecha no cambió de día: {s}")
reloj("05:00:30", "2026-12-29"); es("al otro día", "Buenos días"); cierres("noche")

paso("4. Nombre largo, letra grande, sin saludo, sin animaciones y el toque")
caso(nombre="Maximiliano Alejandro"); arriba("4_nombre_largo"); medidas()
sh("settings put system font_scale 1.3"); caso(nombre="Maximiliano Alejandro"); arriba("4_letra_grande"); medidas(); sh("settings put system font_scale 1.0")
caso(tarjetas=()); es("con el saludo apagado", None, 5); arriba("4_sin_saludo")
sh("settings put global animator_duration_scale 0"); reloj("13:00:00", "2026-12-29"); caso(nombre=""); es("sin animaciones", "Buenas tardes", 5); arriba("4_sin_nombre")
reloj("13:31:30", "2026-12-29"); es("sin animaciones, a los 30 minutos", None); arriba("4_sin_animaciones"); sh("settings put global animator_duration_scale 1")
sh(f"input tap {40 * D // 160} {renglon()}"); time.sleep(4); r = sh("dumpsys activity activities | grep -m1 -iE 'ResumedActivity'").strip(); print("al tocar la línea:", r)
if P in r: fallas.append("tocar la línea no abrió el calendario")
inicio(2); cierres("detalles")

paso("5. El Clásico sigue con su tarjeta de 20 minutos")
reloj("14:00:00", "2026-12-29"); caso("CLASSIC"); espera("clásico", "Buenas tardes, Prueba"); arriba("5_clasico"); reloj("14:21:30", "2026-12-29"); time.sleep(64)
t = textos(170 * D // 160); print(t); arriba("5_clasico_despues")
if any("Buenas" in x for x in t): fallas.append("en el Clásico el saludo no se fue a los 20 minutos")
cierres("clásico")

paso("6. Ajustes")
caso(); ajustes(5); foto("6_ajustes", ancho=400)
if tocar("Datitos", 2, exacto=True): foto("6_datitos", ancho=400); print(textos())
cierres("ajustes")

"""De dos en dos, el clima abajo y las animaciones, en cámara lenta y apagadas."""
KINDS = ["route", "torch", "calendar", "rain", "music", "greeting", "battery", "notices", "traffic", "google"]
CUENTAS = ["whatsapp", "telegram", "outlook", "gmail", "twitter", "calls", "sms", "sun", "alarm"]
Y = {540: 80, 300: 95, 320: 48}[D] * D // 160  # justo por la fecha
hora = int(time.time()) // 3600 * 3600
CLIMA = '{"at":%d,"current":{"temperature_2m":17,"weather_code":2,"is_day":1},"hourly":{"time":[%s],"precipitation_probability":[%s]}}' % (
    int(time.time() * 1000), ",".join(str(hora + h * 3600) for h in range(24)), ",".join("10" for h in range(24)))
LEER = API > 29  # en Android 10, leer la pantalla hace que se pierdan los toques


def caso(d, nombre, tarjetas, cuentas):
    global n
    n = f"{nombre}_{d[:3].lower()}"; print("===", n)
    v = {**{f"on_{k}": k in tarjetas for k in KINDS}, **{f"on_{k}": k in cuentas for k in CUENTAS}}
    guardar(design=d, user_name="Prueba", greeted="x", weather=CLIMA, weather_place="40.42,-3.70", gmail_account="prueba@example.com", **{**v, **ids(), **CIUDAD})


def dedo(ms=900, vuelve=False):
    a, b = (1, 9) if vuelve else (9, 1); sh(f"input swipe {W * a // 10} {Y} {W * b // 10} {Y} {ms}"); time.sleep(1.5)


def lee(donde):
    if not LEER: return []
    t = textos(170 * D // 160); print("se lee:", donde, t); return t


def paginas(cuantas, *esperados):
    todo = []
    for i in range(cuantas):
        arriba(f"{n}_{i + 1}"); t = lee(f"{n} {i + 1}"); todo += t
        if len([x for x in t if x.startswith("«")]) > 3: fallas.append(f"{n}: más de dos en la página {i + 1}: {t}")
        if i < cuantas - 1: dedo()
    if LEER:
        for e in esperados:
            if not any(e == x or len(e) > 2 and e in x for x in todo): fallas.append(f"{n}: falta {e}")
    cierres(n)


def velocidad(v): sh(f"settings put global animator_duration_scale {v}"); time.sleep(1)


def rafaga(nombre, cuantas, antes="true"):
    sh("rm -f /data/local/tmp/r*.png"); print(sh(antes + "; for i in $(seq 1 %d); do screencap -p /data/local/tmp/r$i.png; cut -d' ' -f1 /proc/uptime; done" % cuantas, t=120).split())
    for i in range(1, cuantas + 1):
        f = f"/tmp/{API}_{nombre}_{i}.png"; adb("pull", f"/data/local/tmp/r{i}.png", f)
        r = subprocess.run(["java", f"{AQUI}/Achicar.java", f, f"{API}_{nombre}_{i}", "480", "0", "0", "1", str(150 * D / 160 / H)], capture_output=True, text=True)
        print(r.stdout if r.returncode == 0 else "sin captura " + r.stderr[:300])


def dormir(): sh("svc power stayon false; input keyevent SLEEP"); time.sleep(3); print("pantalla:", sh("dumpsys power | grep -m1 mWakefulness=").strip())
DESPIERTA = "input keyevent WAKEUP; wm dismiss-keyguard; sleep 1"


instalar(); apps(); sh(f"appwidget grantbind --package {P} --user 0")
orden("com.twitter.android", "avisos", 5); orden("com.twitter.android", "fondo")
inicio(6); inicio(3); print("widgets escondidos:", ids()); cierres("arranque")
DISENOS = {"animar_exp": ["EXPRESSIVE"], "animar_cla": ["CLASSIC"]}.get(PARTE, ["EXPRESSIVE", "CLASSIC"])
for d in DISENOS:
  paso(d)
  if PARTE == "datitos":
    caso(d, "1_uno", [], []); paginas(1)
    caso(d, "3_tres", [], ["whatsapp", "twitter"]); paginas(2, "5")
    caso(d, "5_cinco", [], ["whatsapp", "telegram", "twitter", "sun"]); paginas(3, "5")
    caso(d, "7_siete", ["greeting"], ["whatsapp", "telegram", "outlook", "gmail", "twitter", "sun"]); paginas(5, "Prueba", "5")
    if d == "EXPRESSIVE":
        inicio(2)
        for _ in range(4): dedo(vuelve=True)
        t = lee("saludo solo con la fecha")
        if any("°" in x or "grados" in x for x in t): fallas.append("el clima sigue arriba")
    continue
  if True:
    paso(d + ": las animaciones, 20 veces más lentas")
    caso(d, "a", ["greeting"], ["twitter"]); velocidad(20); k = d[:3].lower()
    sh(f"input swipe {W * 9 // 10} {Y} {W * 2 // 10} {Y} 2500 >/dev/null 2>&1 &"); rafaga(f"a1_deslizar_{k}", 6); time.sleep(3); caso(d, "a", ["greeting"], ["twitter"])
    velocidad(1); inicio(2); dedo(); arriba(f"a2_quieto_{k}"); velocidad(20)
    orden("com.twitter.android", "mas", 6); rafaga(f"a3_numero_{k}", 6); time.sleep(6)
    if LEER and "6" not in lee("con uno más"): fallas.append("el número no cambió")
    orden("com.google.android.googlequicksearchbox", "clima", 21); rafaga(f"a4_misma_foto_{k}", 2)
    dormir(); rafaga(f"a5_enciende_{k}", 9, DESPIERTA); time.sleep(14); arriba(f"a5_enciende_{k}_fin")
    ajustes(3); sh("input keyevent HOME"); time.sleep(1); rafaga(f"a6_vuelve_de_app_{k}", 2)
    orden("com.google.android.googlequicksearchbox", "clima", 17); rafaga(f"a7_otro_clima_{k}", 6); time.sleep(12); arriba(f"a7_otro_clima_{k}_fin")
    if LEER and "17°" not in " ".join(lee("con otro clima")): fallas.append("el clima no cambió")
    if d == "EXPRESSIVE":
        velocidad(1); dedo(vuelve=True); arriba("a8_saludo"); velocidad(20); dormir(); sh(DESPIERTA); time.sleep(3); arriba("a8_saludo_enciende")
        sh(f"input swipe {W * 9 // 10} {Y} {W // 10} {Y} 900"); rafaga("a8_llega_al_clima", 7); time.sleep(14); arriba("a8_fin")
    orden("com.google.android.googlequicksearchbox", "clima", 21); cierres("lentas " + k)

    paso(d + ": con las animaciones apagadas")
    velocidad(0); time.sleep(1); arriba(f"z1_{k}")
    orden("com.twitter.android", "mas", 7); arriba(f"z2_numero_{k}")
    dormir(); rafaga(f"z3_enciende_{k}", 2, DESPIERTA)
    sh(f"input swipe {W // 10} {Y} {W * 9 // 10} {Y} 900"); time.sleep(1); arriba(f"z4_tarjeta_{k}"); sh(f"input swipe {W * 9 // 10} {Y} {W // 10} {Y} 900"); time.sleep(1); arriba(f"z5_vuelve_{k}")
    velocidad(1); cierres("apagadas " + k)
sh(f"input tap {40 * D // 160} {Y}"); time.sleep(4); r = sh("dumpsys activity activities | grep -m1 -iE 'ResumedActivity'").strip(); print("al tocar la fecha:", r); foto("toca_la_fecha", ancho=200)
if P in r: fallas.append("tocar la fecha no abrió nada")
ajustes(5); foto("ajustes")

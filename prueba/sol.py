"""El sol, solo de media hora antes a cuatro minutos después: con el inicio abierto, la pantalla apagada y en los dos diseños."""
import math
exec(compile(open(f"{AQUI}/formas.py").read().split("\ninstalar();")[0], "formas", "exec"))
CIUDAD = dict(place_name="Quito", place_latitude=-0.2, place_longitude=-78.5)


def sol(t):
    """La misma cuenta del launcher: salida y puesta del día de [t], sin segundos."""
    la, lo = CIUDAD["place_latitude"], CIUDAD["place_longitude"]; s = lambda g: math.sin(math.radians(g))
    noon = (t - 5 * 3600) // 86400 * 86400 + 17 * 3600; day = round(noon / 86400 + 2440587.5 - 2451545.0 + lo / 360); n = day - lo / 360
    m = 357.5291 + .98560028 * n; c = 1.9148 * s(m) + .02 * s(2 * m) + .0003 * s(3 * m); e = m + c + 180 + 102.9372
    tr = 2451545.0 + n + .0053 * s(m) - .0069 * s(2 * e); d = math.asin(s(e) * s(23.4397)); h = math.degrees(math.acos((s(-.833) - s(la) * math.sin(d)) / (math.cos(math.radians(la)) * math.cos(d)))) / 360
    return [int((x - 2440587.5) * 86400) // 60 * 60 for x in (tr - h, tr + h)]


def reloj(t): sh(f"date @{int(t)} >/dev/null"); time.sleep(.5)
def hm(t): return sh(f"date -d @{int(t)} +%H:%M:%S").strip()
def ver(que, debe):
    t = [x.strip("«»") for x in textos(dp(190))]; hay = next((x for x in t if "sol s" in x), None); print(f"{hm(ahora())} | {que} | sol: {hay} | {t}")
    if bool(hay) != debe: fallas.append(f"{que}: {'no está' if debe else 'sigue ahí'}: {t}")
    return hay
def espera_hasta(t): time.sleep(max(0, t - ahora()))


instalar(); apps(); sh(f"appwidget grantbind --package {P} --user 0"); sh("settings put global auto_time 0")
orden("com.whatsapp", "avisos", 2); orden("com.twitter.android", "avisos", 5); orden("com.twitter.android", "fondo"); inicio(4); cierres("arranque")
HOY = sol(ahora() + 86400); print("salida y puesta:", [hm(x) for x in HOY])
G = dict(tarjetas=(), cuentas=("weather", "whatsapp", "sun")); UNA = dict(tarjetas=(), cuentas=("weather", "sun"))
for nombre, h in zip(("amanecer", "anochecer"), HOY):
    paso(f"{nombre}: llega y se va con el inicio abierto")
    reloj(h - 1800 - 60); caso(**UNA); ver("antes de la media hora", False); hoja(f"{nombre}_1_antes")
    espera_hasta(h - 1800 + 4); ver("a la media hora", True); hoja(f"{nombre}_2_sale")
    reloj(h + 170); caso(**G); deslizar(1); ver("a los 3 minutos", True); hoja(f"{nombre}_4_despues"); medidas()
    espera_hasta(h + 240 + 4); ver("a los 4 minutos, viendo su página", False); hoja(f"{nombre}_5_se_fue"); medidas(); cierres(nombre)

paso("La pantalla apagada")
def duerme(): sh("svc power stayon false; input keyevent SLEEP"); time.sleep(4)
def despierta(): sh("input keyevent WAKEUP; wm dismiss-keyguard; svc power stayon true"); time.sleep(4)
h = HOY[1]
reloj(h - 3600); caso(**UNA); ver("una hora antes", False); duerme(); reloj(h - 600); despierta(); ver("prende la pantalla a los 10 minutos antes", True); hoja("apagada_1_llega")
duerme(); reloj(h + 212); despierta(); ver("prende justo antes de irse", True); espera_hasta(h + 246); ver("se va solo", False)
reloj(h - 600); caso(**UNA); ver("otra vez", True); duerme(); reloj(h + 900); despierta(); ver("prende ya de noche", False); hoja("apagada_2_se_fue"); cierres("pantalla")

paso("El sol solo, y a mediodía")
reloj(h + 200); caso(tarjetas=(), cuentas=("sun",)); ver("el único datito", True); hoja("solo_1"); espera_hasta(h + 246); ver("el único datito se va", False); hoja("solo_2")
reloj(h - 6 * 3600); caso(**G); ver("mediodía", False); hoja("mediodia")

paso("El Clásico")
for nombre, h in zip(("amanecer", "anochecer"), HOY):
    reloj(h - 900); caso("CLASSIC", **UNA); ver(f"clásico, {nombre}", True); hoja(f"clasico_{nombre}")
reloj(h + 180); caso("CLASSIC", **UNA); ver("clásico, a los 3 minutos", True); espera_hasta(h + 246); ver("clásico, se va", False); hoja("clasico_se_fue")
reloj(HOY[0] - 900); caso("CLASSIC", tarjetas=("greeting",), cuentas=("weather",)); ver("saludo del clásico cerca del amanecer", True); hoja("clasico_saludo_1")
reloj(h - 5 * 3600); caso("CLASSIC", tarjetas=("greeting",), cuentas=("weather",)); ver("saludo del clásico a la tarde", False); hoja("clasico_saludo_2"); cierres("clásico")
caso(**G); ajustes(4)
if tocar("Datitos", 2, exacto=True): [sh(f"input swipe {W // 2} {H * 80 // 100} {W // 2} {H * 35 // 100} 500") or time.sleep(1.5) for _ in range(3)]; foto("ajustes", ancho=480); print(textos()[-14:])
cierres("ajustes")

"""Con la pantalla apagada un buen rato: el sol, solo de media hora antes a cuatro minutos después: con el inicio abierto, la pantalla apagada y en los dos diseños."""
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
paso("La pantalla apagada")
def duerme(): sh("svc power stayon false; input keyevent SLEEP"); time.sleep(9)
def despierta(): sh("input keyevent WAKEUP; wm dismiss-keyguard; svc power stayon true"); time.sleep(4)
h = HOY[1]
reloj(h - 3600); caso(**UNA); ver("una hora antes", False); duerme(); reloj(h - 600); despierta(); ver("prende la pantalla a los 10 minutos antes", True); hoja("apagada_1_llega")
duerme(); reloj(h + 208); despierta(); ver("prende justo antes de irse", True); espera_hasta(h + 246); ver("se va solo", False)
reloj(h - 600); caso(**UNA); ver("otra vez", True); duerme(); reloj(h + 900); despierta(); ver("prende ya de noche", False); hoja("apagada_2_se_fue"); cierres("pantalla")


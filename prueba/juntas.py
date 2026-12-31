"""La música y Maps en una sola fila del cajón: de pie, acostado, tocando, con letra grande y con avisos raros."""
exec(compile(open(f"{AQUI}/acostado.py").read(), "acostado", "exec"))
MAPS, MUS = "com.google.android.apps.maps", "prueba.musica"
ESCUCHA = f"{P}/com.android.launcher3.notification.NotificationListener"
IZQ = dict(t="300 m · Gira a la izquierda hacia Av. Luna", x="Llegada: 10:20 p. m.", a=0)
RECTO = dict(t="1.2 km · Sigue recto por Calle Vivian", x="Llegada: 10:20 p. m.", a=1)


def orden(paquete, q, t_=1.2, **k):
    sh(f"am broadcast -f 32 -n {paquete}/prueba.Orden --es q {q}" + "".join(f" --e{'i' if isinstance(v, int) else 's'} {n} " + (str(v) if isinstance(v, int) else f"'{v}'") for n, v in k.items())); time.sleep(t_)


def ruta(p=46, t_=1.2, **k):
    d = dict(IZQ); d.update(k)
    if API < 36: d.update(t=d["t"].split(" · ")[0], x=d["t"].split(" · ")[-1], s="12 min · 4.6 km · 10:20 p. m.") if " · " in d["t"] else None
    orden(MAPS, "ruta", t_, p=p, **d)


def musica(suena=1, t_=1.4, **k): orden(MUS, "musica", t_, suena=suena, **k)
def nada(q, t_=1.4): orden(q, "nada", t_)


def vistas():
    """Las vistas del cajón con su lugar en la pantalla, sin usar el lector de pantalla."""
    t = sh(f"dumpsys activity {L}"); r, pila = {}, []
    for l in t.splitlines():
        m = re.match(r"^(\s+)([\w.$]+)\{(\S+) (\S+) (\S+) (-?\d+),(-?\d+)-(-?\d+),(-?\d+)(.*)\}?", l)
        if not m: continue
        n = len(m[1]); x0, y0, x1, y1 = map(int, m.group(6, 7, 8, 9))
        while pila and pila[-1][0] >= n: pila.pop()
        px, py, ve = pila[-1][1:] if pila else (0, 0, True)
        v = ve and m[4][0] == "V"; pila.append((n, px + x0, py + y0, v))
        i = re.search(r"id/(\w+)", m[10])
        if i and (i[1].startswith("nova_") or i[1] == "prediction_row"): r[i[1]] = (px + x0, py + y0, px + x1, py + y1, v)
    return r


def lugar(v, *ids):
    print("   " + " | ".join(f"{i[5:]} " + ("no" if i not in v else ("" if v[i][4] else "escondida ") + str([round(a * 160 / D) for a in v[i][:4]])) for i in ids))


FILA = ("nova_now_row", "nova_media_row", "nova_nav_row")


def tocar(v, i, fx=.5, fy=.5, largo=False):
    x0, y0, x1, y1, _ = v[i]; x, y = int(x0 + (x1 - x0) * fx), int(y0 + (y1 - y0) * fy)
    sh(f"input swipe {x} {y} {x} {y} 900" if largo else f"input tap {x} {y}")


def ver(que, ancho=420, girado=False, foto_=True):
    v = vistas(); lugar(v, *FILA)
    if foto_: fotos(que, ancho)
    else: cierres(que)
    return v


def ancho(v, i): return v[i][2] - v[i][0] if i in v and v[i][4] else 0


sh("cmd overlay enable-exclusive --category com.android.internal.display.cutout.emulation.hole"); time.sleep(3)
for a in (MAPS, MUS): sh(f"pm grant {a} android.permission.POST_NOTIFICATIONS")
A = dict(pref_workspaceRows=5, pref_workspaceColumns=4, pref_hotseatColumns=4, pref_allowRotation=True)


def preparar():
    ajustar(**A); almacen(home_icon_size_factor=1.5, show_icon_labels_on_home_screen=False); sh(f"cmd notification allow_listener {ESCUCHA}"); arrancar(8)


def quieto_(quien):
    """El cajón de pie y acostado sin nada, y con la música en pausa: tienen que salir igual que en main."""
    r = {}
    girar(0); inicio(2); deslizar(False); time.sleep(1.5); r["cajon"] = png(quien + "_cajon"); inicio(1.5); deslizar(False); time.sleep(1.5); r["cajon_bis"] = png(quien + "_cajon_bis"); z = {"cajon": vistas().get("prediction_row")}
    girar(1); time.sleep(1); inicio(1.5); deslizar(True); time.sleep(1); r["cajon_acostado"] = png(quien + "_cajon_acostado"); z["cajon_acostado"] = vistas().get("prediction_row"); girar(0); inicio(2)
    musica(0); deslizar(False); time.sleep(2.5); r["musica"] = png(quien + "_musica"); z["musica"] = vistas().get("prediction_row"); r["tapar"] = z
    if "nova_media_row" in vistas(): lugar(vistas(), *FILA, "nova_media_play_pause", "nova_media_progress", "nova_media_next", "nova_media_custom_1", "nova_media_custom_2", "nova_media_device", "nova_media_title", "nova_media_subtitle")
    inicio(1.5); nada(MUS); cierres("quieto " + quien); return r


paso("con el de main")
if not poner(VIEJO): sys.exit("no entró el de main")
preparar(); viejo = quieto_("main"); ruta(46); musica(1); deslizar(False); time.sleep(2); fotos("main_las_dos", 360); inicio(1); nada(MAPS); nada(MUS)
paso("con el nuevo")
if not poner(APK): sys.exit("no entró el nuevo")
sh(f"cmd notification allow_listener {ESCUCHA}"); arrancar(8); nuevo = quieto_("nuevo")
from PIL import ImageDraw


def distinto(a, b, tapar):
    """Cuántos puntos cambian y dónde, sin la barra de estado ni las sugerencias, que cambian solas."""
    a, b = a.copy(), b.copy()
    for im in (a, b):
        if tapar: ImageDraw.Draw(im).rectangle(tapar[:4], fill=0)
    w, h = a.size; caja = (0, alto_estado + 4, w, h); d = ImageChops.difference(a.crop(caja), b.crop(caja)).convert("L").point(lambda p: 255 if p > 24 else 0)
    return sum(d.histogram()[128:]), d.getbbox()


print("main contra main, al abrir el cajón otra vez:", distinto(Image.open(viejo["cajon"]).convert("RGB"), Image.open(viejo["cajon_bis"]).convert("RGB"), viejo["tapar"]["cajon"]))
for k in ("cajon", "cajon_acostado", "musica"):
    a, b = Image.open(viejo[k]).convert("RGB"), Image.open(nuevo[k]).convert("RGB")
    print(k, "sugerencias en", viejo["tapar"][k], nuevo["tapar"][k])
    w, h = a.size; m, donde = distinto(a, b, viejo["tapar"][k]); comprobar(f"{k} se ve igual que en main", m < w * h * .0006, f"{m} puntos {donde}")
    if m >= w * h * .0006: achicar(viejo[k], "main_" + k, 380); achicar(nuevo[k], "nuevo_" + k, 380)

paso("de pie, las dos")
musica(1); ruta(46); deslizar(False); time.sleep(2); v = ver("las_dos", 540)
total = v["nova_now_row"][2] - v["nova_now_row"][0]
comprobar("Maps en píldora a la derecha y la música más ancha", 0 < ancho(v, "nova_nav_row") < total * .3 < ancho(v, "nova_media_row"))
comprobar("la fila mide lo mismo que la música sola", abs((v["nova_now_row"][3] - v["nova_now_row"][1]) - dp(182)) <= 2, str(v["nova_now_row"]))
alto = v["nova_now_row"][1], v["nova_now_row"][3]
RECORTE = (0, max(0, alto[0] / H - .02), 1, (alto[1] - alto[0]) / H + .06)
tocar(v, "nova_nav_row"); time.sleep(1.5); v = ver("toque_maps", 540)
comprobar("al tocar la píldora Maps crece y la música queda en píldora", ancho(v, "nova_media_row") < total * .3 < ancho(v, "nova_nav_row"))
comprobar("Salir se ve", v.get("nova_nav_exit", (0, 0, 0, 0, False))[4]); lugar(v, "nova_nav_exit", "nova_nav_arrival", "nova_nav_road", "nova_nav_distance", "nova_nav_instruction")
sh("logcat -c"); tocar(v, "nova_media_play_pause"); time.sleep(1.2); g = sh("logcat -d -s prueba:I"); comprobar("la pausa de la píldora funciona", "pausa" in g, g[-200:]); v = ver("musica_en_pausa", foto_=False)
comprobar("tocar la pausa no cambia el tamaño", ancho(v, "nova_media_row") < total * .3); achicar(png("pausa"), "pausa", 540, RECORTE)
tocar(v, "nova_media_next"); time.sleep(1.5); g = sh("logcat -d -s prueba:I"); comprobar("siguiente de la píldora funciona", "siguiente" in g, g[-200:])
tocar(v, "nova_media_row", .5, .12); time.sleep(1.5); v = ver("toque_musica", foto_=False); comprobar("al tocar la música vuelven", ancho(v, "nova_nav_row") < total * .3); achicar(png("vuelta"), "vuelta", 540, RECORTE)
tocar(v, "nova_nav_row", largo=True); time.sleep(1.5); v = vistas(); comprobar("mantener presionada la píldora también la agranda", ancho(v, "nova_nav_row") > total * .5)
tocar(v, "nova_nav_row", .7, .2, largo=True); time.sleep(1.5); v = vistas(); comprobar("mantener presionada la grande la vuelve píldora", 0 < ancho(v, "nova_nav_row") < total * .3); cierres("tocar")

paso("en movimiento")
x0, y0, x1, y1, _ = v["nova_nav_row"]
sh("settings put global animator_duration_scale 8"); time.sleep(.3)
sh(f"cd /data/local/tmp; rm -f t_*; (input tap {(x0 + x1) // 2} {(y0 + y1) // 2} &) ; for i in 1 2 3 4 5 6; do screencap -p t_$i.png; done", t=90); sh("settings put global animator_duration_scale 1")
for i in range(1, 7): adb("pull", f"/data/local/tmp/t_{i}.png", f"/tmp/t_{i}.png"); achicar(f"/tmp/t_{i}.png", f"crece_{i}", 300, RECORTE)
time.sleep(4); v = vistas(); tocar(v, "nova_media_row", .5, .12); time.sleep(1.5); cierres("movimiento")
ruta(60, 2.5, **RECTO); achicar(png("giro"), "giro", 540, RECORTE)

paso("una se va y vuelve")
nada(MUS, 2); v = ver("solo_maps", 420); comprobar("sin música, Maps ocupa todo el ancho", ancho(v, "nova_nav_row") == total and ancho(v, "nova_media_row") == 0, str(v.get("nova_nav_row")))
tocar(v, "nova_nav_row", .6, .2, largo=True); time.sleep(1.5); v = vistas(); lugar(v, *FILA); achicar(png("contraida"), "maps_contraida", 540, RECORTE); tocar(v, "nova_nav_row", .6, .2, largo=True); time.sleep(1.2)
musica(1, 2); v = vistas(); lugar(v, *FILA); comprobar("vuelve la música y Maps se hace a un lado", 0 < ancho(v, "nova_nav_row") < total * .3)
nada(MAPS, 2); v = vistas(); lugar(v, *FILA); comprobar("termina el viaje y la música ocupa todo", ancho(v, "nova_media_row") == total and ancho(v, "nova_nav_row") == 0); achicar(png("solo_musica"), "solo_musica", 540, RECORTE)
nada(MUS, 1.5); v = vistas(); lugar(v, *FILA); comprobar("sin nada la fila no ocupa lugar", ancho(v, "nova_now_row") == 0); cierres("se van")
ruta(0, 2.5, t="Dirígete hacia el norte por Calle de las Estrellas", x="Llegada: 10:20 p. m."); v = vistas(); lugar(v, *FILA); achicar(png("empieza"), "empieza", 540, RECORTE)
girar(1); time.sleep(1); inicio(1.5); deslizar(True); time.sleep(1.5); fotos("acostado_empieza", 900); musica(1, 2); fotos("acostado_empieza_con_musica", 900); nada(MUS, 1); girar(0); time.sleep(1.5); inicio(1.5); deslizar(False); time.sleep(1.5)
musica(1, 2); achicar(png("empieza2"), "empieza_con_musica", 540, RECORTE)
ruta(46, 2, t="300 m · Gira a la izquierda hacia Avenida General Escandón y Calle de los Conquistadores"); v = vistas(); tocar(v, "nova_nav_row"); time.sleep(1.5); achicar(png("larga"), "calle_larga", 540, RECORTE)
ruta(-1, 2, t="450 m · Sigue recto"); achicar(png("sinbarra"), "sin_barra", 540, RECORTE); cierres("textos")
v = vistas(); sh("logcat -c"); tocar(v, "nova_nav_exit"); time.sleep(2); g = sh("logcat -d -s prueba:I"); comprobar("Salir manda la orden de Maps", "salir" in g, g[-200:]); nada(MAPS, 2); v = vistas(); comprobar("y la música vuelve a todo el ancho", ancho(v, "nova_media_row") == total); lugar(v, *FILA)
v = vistas(); tocar(v, "nova_media_row", .4, .5, largo=True); time.sleep(1.5); ruta(46, 2); v = vistas(); lugar(v, *FILA); achicar(png("contraida2"), "musica_contraida_y_maps", 540, RECORTE)
tocar(v, "nova_nav_row"); time.sleep(1.5); achicar(png("contraida3"), "maps_grande_y_musica_contraida", 540, RECORTE); lugar(vistas(), *FILA); v = vistas(); tocar(v, "nova_media_row", .5, .12); time.sleep(1.2); v = vistas(); tocar(v, "nova_media_row", .4, .5, largo=True); time.sleep(1.2); cierres("contraída")

paso("acostado")
girar(1); time.sleep(1.5); inicio(1.5); deslizar(True); time.sleep(1.5); v = ver("acostado_las_dos", 1100); total = v["nova_now_row"][2] - v["nova_now_row"][0]
comprobar("la fila acostada es baja", abs((v["nova_now_row"][3] - v["nova_now_row"][1]) - dp(104)) <= 2, str(v["nova_now_row"])); lugar(v, "nova_media_progress", "nova_media_title", "nova_media_play_pause", "nova_nav_chip", "nova_nav_distance", "nova_nav_instruction")
tocar(v, "nova_nav_row"); time.sleep(1.5); v = ver("acostado_maps", 1100); lugar(v, "nova_nav_exit", "nova_nav_arrival", "nova_nav_foot"); comprobar("acostado, Maps crece con Salir", ancho(v, "nova_nav_row") > ancho(v, "nova_media_row") and v["nova_nav_exit"][4])
tocar(vistas(), "nova_media_row", .5, .09); time.sleep(1.2); ruta(46, 2, t="12.5 km · Sigue recto por Calle Vivian", a=1); fotos("acostado_lejos", 900); ruta(46, 1); nada(MUS, 2); v = ver("acostado_solo_maps", 1000); nada(MAPS, 1.5); musica(1, 2); v = ver("acostado_solo_musica", 1000)
ruta(46, 1); girar(0); time.sleep(2); inicio(1.5); deslizar(False); time.sleep(1.5); v = ver("de_pie_otra_vez", 360); comprobar("de pie vuelve a su alto", abs((v["nova_now_row"][3] - v["nova_now_row"][1]) - dp(182)) <= 2, str(v["nova_now_row"]))

paso("deslizar la lista y cambiar de pestaña")
sh(f"input swipe {W // 2} {H * 8 // 10} {W // 2} {H * 3 // 10} 500"); time.sleep(1.5); fotos("lista_abajo", 300); sh(f"input swipe {W // 2} {H * 4 // 10} {W // 2} {H * 9 // 10} 300"); time.sleep(2); v = ver("lista_arriba", 300)

paso("avisos raros")
for n in range(5):
    orden(MAPS, "rara", 2, n=n); v = vistas(); lugar(v, *FILA); cierres(f"aviso raro {n}"); print("   ", activa(), estado())
    w = [l for l in adb("logcat", "-d", "-v", "brief", "NavCardRow:V", "MediaCardRow:V", "*:S").splitlines() if "beginning" not in l]; print("\n".join(w[:4]))
achicar(png("raro"), "raro", 360, RECORTE); nada(MAPS); nada(MUS); inicio(2); sh("cmd uimode night no"); time.sleep(4); arrancar(6); musica(1); ruta(46); deslizar(False); time.sleep(2); ver("claro", 360); v = vistas(); tocar(v, "nova_nav_row"); time.sleep(1.5); achicar(png("claro2"), "claro_maps", 540, RECORTE)

paso("letra grande")
inicio(1); sh("settings put system font_scale 1.3"); time.sleep(4); arrancar(6); musica(1); ruta(46); deslizar(False); time.sleep(2); achicar(png("letra"), "letra_grande", 540, RECORTE); v = vistas(); tocar(v, "nova_nav_row"); time.sleep(1.5); achicar(png("letra2"), "letra_grande_maps", 540, RECORTE)
girar(1); time.sleep(1); inicio(1.5); deslizar(True); time.sleep(1.5); tocar(vistas(), "nova_media_row", .5, .09); time.sleep(1.2); fotos("letra_grande_acostado", 900); cierres("letra grande")

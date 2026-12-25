"""El dock y la barra de abajo: distancia, toques, nombres, filas, páginas y girado."""
import struct
DS = f"/data/data/{P}/files/datastore/preferences.preferences_pb"


def almacen(**v):
    """Agrega ajustes al DataStore: mapa de texto a valor (1 = sí/no, 2 = número)."""
    b = b""
    for k, e in v.items():
        val = b"\x08" + bytes([e]) if isinstance(e, bool) else b"\x15" + struct.pack("<f", e)
        k = k.encode(); ent = b"\x0a" + bytes([len(k)]) + k + b"\x12" + bytes([len(val)]) + val
        b += b"\x0a" + bytes([len(ent)]) + ent
    sh(f"am force-stop {P}"); open("/tmp/mas.pb", "wb").write(b); adb("push", "/tmp/mas.pb", "/data/local/tmp/mas.pb")
    d = DS.rsplit("/", 1)[0]
    print(sh(f"mkdir -p {d}; cat /data/local/tmp/mas.pb >> {DS}; chown -R $(stat -c %U:%G /data/data/{P}/files) {d}; chmod 700 {d}; chmod 600 {DS}; restorecon -R {d}; ls -l {DS}").strip())


def perfil():
    t = sh(f"dumpsys activity {P}/app.lawnchair.LawnchairLauncher"); r = {}
    for k in ("hotseatBarSizePx", "hotseatCellHeightPx", "hotseatBarBottomSpacePx", "hotseatQsbHeight", "iconSizePx", "iconTextSizePx", "iconDrawablePaddingPx", "cellHeightPx", "numHotseatRows"):
        m = re.search(rf"\b{k}: (-?[\d.]+)", t)
        if m: r[k] = float(m[1])
    return r


def mirar(que, nombres=False, filas=1, fijo=True):
    paso(que); inicio(2); p = perfil(); print(p)
    foto(que, 720, (0, .5, 1, .5)); cierres(que)
    if not p: return comprobar("se leen las medidas en " + que, False)
    c, i = p["hotseatCellHeightPx"], p["iconSizePx"]
    ic = (filas - 1) * c + c // 2 + max(round(i * .92 / 2), i // 2 + p.get("iconDrawablePaddingPx", 0) + p.get("iconTextSizePx", 0) * 1.17 if nombres else 0)
    barra_ = p["hotseatBarSizePx"] - p["hotseatBarBottomSpacePx"] - p["hotseatQsbHeight"]
    g = (barra_ - ic) * 160 / D
    print(f"del ícono al lugar de la barra: {g:.1f} dp; a la pastilla de 66: {g + 7:.1f}; a la barra normal: {g + 14:.1f}")
    if fijo and not nombres: comprobar(f"hueco de 13 dp con el widget en {que}", abs(g + 7 - 13) < .7, f"{g + 7:.1f}")
    comprobar("no se montan en " + que, g >= 5, f"{g:.1f}")
    return p


def widget(si=True):
    f = f"/data/data/{P}/shared_prefs/launcher_xiaomi_bar_widgets.xml"
    if not si: sh(f"am force-stop {P}; rm -f {f}"); ser_inicio(); inicio(5); return
    sh(f"appwidget grantbind --package {P} --user 0", check=True); inicio(3)
    sh(f"am start -n {P}/app.lawnchair.nova.BarWidgetActivity --es slot dock --ecn provider com.freddzen.luna/prueba.Barra", check=True); time.sleep(4)
    print(sh(f"cat {f}")); inicio(2)


def tocar(que, x, y, esperado):
    inicio(2); sh(f"input tap {int(x)} {int(y)}"); time.sleep(3); a = activa()
    comprobar(que, (esperado in a) if esperado else P + "/" not in a, a); cierres(que)


p = mirar("barra normal")
widget(); p = mirar("widget")
if p:
    lugar = H - p["hotseatBarBottomSpacePx"] - p["hotseatQsbHeight"]; hs = H - p["hotseatBarSizePx"]
    fondo_icono = hs + p["hotseatCellHeightPx"] // 2 + round(p["iconSizePx"] * .46)
    tocar("tocar el borde de arriba del widget lo abre", W * .4, lugar + dp(7 + 4), "freddzen.luna")
    tocar("tocar el borde de abajo del primer ícono abre su app", W / 8, fondo_icono - dp(5), "")
almacen(home_icon_size_factor=1.5); ser_inicio(); inicio(6); mirar("widget e iconos grandes")
if API >= 30: medidas("inicio con íconos grandes")
paso("arrastrar un ícono del dock"); p = perfil()
if API >= 30 and p:
    x, y = W // 8, int(H - p["hotseatBarSizePx"] + p["hotseatCellHeightPx"] // 2)
    sh(f"input motionevent DOWN {x} {y}; sleep 1; " + " ".join(f"input motionevent MOVE {x + (W // 2 - x) * i // 6} {y - (y - H // 2) * i // 6};" for i in range(1, 7)))
    time.sleep(1.5); foto("arrastrando", 360)
    sh(" ".join(f"input motionevent MOVE {W // 2 - (W // 2 - x) * i // 6} {H // 2 + (y - H // 2) * i // 6};" for i in range(1, 7))); time.sleep(1.5); foto("de vuelta al dock", 360)
    sh(f"input motionevent UP {x} {y}"); time.sleep(2); foto("soltado", 360); cierres("arrastrar")
foto("pantalla entera", 540)
almacen(enable_label_dock=True); ser_inicio(); inicio(6); mirar("widget y nombres", nombres=True)
almacen(home_icon_size_factor=1.0); ajustar(pref_hotseatRows=2); mirar("nombres y dos filas", nombres=True, filas=2)
almacen(enable_label_dock=False); ajustar(pref_hotseatRows=2); mirar("dos filas", filas=2)
ajustar(pref_hotseatRows=1, pref_dockPages=2); mirar("dos páginas", fijo=False)
ajustar(pref_dockPages=1); widget(False); almacen(home_icon_size_factor=1.5); ser_inicio(); inicio(6); mirar("barra normal e iconos grandes")
paso("girado"); ajustar(pref_allowRotation=True)
sh("settings put system accelerometer_rotation 0; settings put system user_rotation 1"); time.sleep(5); foto("girado", 640); cierres("girado")
sh("settings put system user_rotation 0"); time.sleep(4); foto("de pie otra vez", 360)

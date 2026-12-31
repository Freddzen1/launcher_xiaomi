"""El launcher acostado y de pie: el de main y el nuevo, con la misma pantalla de inicio."""
import sqlite3, struct
from PIL import Image, ImageChops
VIEJO = os.path.join(os.path.dirname(APK), "..", "viejo", "launcher-final.apk")
DS = f"/data/data/{P}/files/datastore/preferences.preferences_pb"
L = f"{P}/app.lawnchair.LawnchairLauncher"


def varint(n):
    b = b""
    while True:
        b += bytes([n & 127 | (128 if n > 127 else 0)]); n >>= 7
        if not n: return b


def almacen(**v):
    """Agrega ajustes al DataStore."""
    b = b""
    for k, e in v.items():
        val = b"\x08" + bytes([e]) if isinstance(e, bool) else b"\x18" + varint(e) if isinstance(e, int) else b"\x2a" + varint(len(e)) + e.encode() if isinstance(e, str) else b"\x15" + struct.pack("<f", e)
        k = k.encode(); ent = b"\x0a" + bytes([len(k)]) + k + b"\x12" + bytes([len(val)]) + val
        b += b"\x0a" + varint(len(ent)) + ent
    sh(f"am force-stop {P}"); open("/tmp/mas.pb", "wb").write(b); adb("push", "/tmp/mas.pb", "/data/local/tmp/mas.pb")
    d = DS.rsplit("/", 1)[0]
    sh(f"mkdir -p {d}; cat /data/local/tmp/mas.pb >> {DS}; chown -R $(stat -c %U:%G /data/data/{P}/files) {d}; chmod 700 {d}; chmod 600 {DS}; restorecon -R {d}")


def arrancar(t=6): ser_inicio(); sh(f"am start -n {L}"); time.sleep(1); inicio(t)


def apps():
    x = sh("cmd package query-activities --brief -a android.intent.action.MAIN -c android.intent.category.LAUNCHER")
    r = [l.strip() for l in x.splitlines() if re.match(r"^\s*[\w.]+/[\w.$]+$", l) and P not in l]
    r = [a.split("/")[0] + "/" + (a.split("/")[0] + a.split("/")[1] if a.split("/")[1].startswith(".") else a.split("/")[1]) for a in r]
    r = list(dict.fromkeys(r))
    return sorted(r, key=lambda a: (not a.startswith(("prueba", "com.freddzen")), a))


def llenar_(filas=5, cols=4, dock=4):
    """Pone la pantalla de inicio escribiendo en su base."""
    B = f"/data/data/{P}/databases"; f = f"launcher_{filas}_{cols}_{dock}.db"
    print(sh(f"ls {B}").split()); sh(f"am force-stop {P}"); time.sleep(1)
    sh(f"rm -rf /data/local/tmp/bd; mkdir /data/local/tmp/bd; cp {B}/{f}* /data/local/tmp/bd/; chmod -R 777 /data/local/tmp/bd")
    subprocess.run("rm -rf /tmp/bd; mkdir /tmp/bd", shell=True); adb("pull", "/data/local/tmp/bd", "/tmp/")
    c = sqlite3.connect(f"/tmp/bd/{f}"); c.execute("delete from favorites")
    A = apps(); print(len(A), "apps", A[:30]); n = [0]
    perfil_ = c.execute("select dflt_value from pragma_table_info('favorites') where name='profileId'").fetchone()[0]

    def poner_(cont, scr, x, y, comp=None, tit="", tipo=0, rank=0):
        n[0] += 1
        it = comp and f"#Intent;action=android.intent.action.MAIN;category=android.intent.category.LAUNCHER;launchFlags=0x10200000;component={comp};end"
        c.execute("insert into favorites(_id,title,intent,container,screen,cellX,cellY,spanX,spanY,itemType,rank,profileId) values(?,?,?,?,?,?,?,1,1,?,?,?)", (n[0], tit, it, cont, scr, x, y, tipo, rank, perfil_)); return n[0]
    i = 0
    for y in range(1, filas):
        for x in range(cols):
            if (x, y) in ((3, 2), (1, filas - 1)): continue
            poner_(-100, 0, x, y, A[i % len(A)], f"App {i + 1}"); i += 1
    for (x, y, cuantas) in ((3, 2, 9), (1, filas - 1, 3)):
        d = poner_(-100, 0, x, y, tit="Juegos", tipo=2)
        for k in range(cuantas): poner_(d, 0, k % 3, k // 3, A[k % len(A)], f"J{k}", rank=k)
    for x in range(cols): poner_(-100, 1, x, x % filas, A[(x + 3) % len(A)], f"Otra {x}")
    for x in range(dock): poner_(-101, x, x, 0, A[(x + 6) % len(A)], f"Dock {x}")
    c.commit(); c.execute("pragma wal_checkpoint(truncate)"); c.close()
    adb("push", f"/tmp/bd/{f}", "/data/local/tmp/bd/nueva.db")
    sh(f"rm -f {B}/{f}-wal {B}/{f}-shm {B}/{f}-journal; cat /data/local/tmp/bd/nueva.db > {B}/{f}; restorecon -R {B}; am force-stop {P}")  # el sistema lo vuelve a abrir solo: así lee lo nuevo


def llenar(filas=5, cols=4, dock=4):
    """Escribe la pantalla y comprueba que quedó; si el launcher la pisó al arrancar, otra vez."""
    for i in range(4):
        llenar_(filas, cols, dock); arrancar(9)
        n = sh(f"sqlite3 /data/data/{P}/databases/launcher_{filas}_{cols}_{dock}.db \"select count(*) from favorites where title='Juegos'\"").strip()
        print("carpetas en la base:", n)
        if n == "2": return
    fallas.append("no quedó la pantalla de prueba")


def girar(r, t=4): sh(f"settings put system accelerometer_rotation 0; settings put system user_rotation {r}"); time.sleep(t)


def png(nombre): f = f"/tmp/{nombre}.png"; open(f, "wb").write(adb("exec-out", "screencap", "-p", bytes_=True)); return f


def fotos(nombre, ancho=1000): achicar(png(nombre), nombre, ancho); cierres(nombre)


def deslizar(a, ms=300, t=2.2):
    """Abre el cajón con el dedo, paso a paso: el celular virtual va lento y un deslizar rápido se pierde."""
    w, h = (H, W) if a else (W, H); x, y = w // 2, h * 78 // 100
    for i in range(2):
        sh(f"input motionevent DOWN {x} {y}; " + " ".join(f"input motionevent MOVE {x} {y - h * k * 72 // 800};" for k in range(1, 9)) + f" input motionevent UP {x} {y - h * 72 // 100}"); time.sleep(t); e = estado()
        if "App" in e: print("el cajón abrió con el dedo", i + 1); return
        print(f"no abrió el cajón ({i + 1}):", e)
    sh(f"am start -a android.intent.action.ALL_APPS -n {L}"); time.sleep(t); print("abierto de otra forma:", estado())


def subir_lista(a):
    """Sube la lista un tanto fijo, sin impulso, para que caiga siempre en el mismo punto."""
    w, h = (H, W) if a else (W, H); y = h * 75 // 100
    sh(f"input motionevent DOWN {w // 2} {y}; " + " ".join(f"input motionevent MOVE {w // 2} {y - h * i // 16};" for i in range(1, 7)) + f" sleep 1; input motionevent UP {w // 2} {y - h * 6 // 16}"); time.sleep(1.5)


def dp_de(que, a=False):
    """Las medidas del launcher en la pantalla de ahora; si hay varias copias, la de esta posición."""
    t = sh(f"dumpsys activity {L}"); B = []
    for m in re.finditer(r"DeviceProfile:\n(.*?)(?:\n\s*\n|\nStats|\Z)", t, re.S):
        b = [l.strip() for l in m[1].splitlines() if "Package index" not in l]; B.append(b)
    q = [b for b in B if f"isLandscape:{str(a).lower()}" in b] or B or [[]]
    print(f"{que}: {len(q[-1])} medidas, {len(B)} copias"); return q[-1]


def claves(b, *q):
    for l in b:
        if any(l.startswith(k) for k in q): print("   ", l)


def nodos(que):
    """Bordes de cada ícono y nombre, para comparar sin mirar la imagen."""
    r = []
    for n in pantalla():
        if P in n.get("package", ""):
            r.append((n.get("text") or n.get("content-desc") or "", n.get("class").split(".")[-1], n.get("bounds")))
    return r


def de_pie(quien):
    """Todo lo que se mira de pie; después se compara entre el de main y el nuevo."""
    r = {}
    girar(0); inicio(3); r["dp"] = dp_de("de pie " + quien); r["inicio"] = png(quien + "_inicio")
    if API >= 30: r["nodos"] = nodos("inicio")
    sh(f"input swipe {W * 9 // 10} {H // 2} {W // 10} {H // 2} 250"); time.sleep(3); r["pagina2"] = png(quien + "_pagina2"); inicio(2); inicio(2)
    deslizar(False); time.sleep(1.5); r["cajon"] = png(quien + "_cajon")
    if API >= 30: r["nodos_cajon"] = nodos("cajón")
    subir_lista(False); r["cajon_abajo"] = png(quien + "_cajon_abajo")
    inicio(2); cierres("de pie " + quien); return r


def comparar(v, n):
    for k in v:
        if k == "dp":
            q = lambda b: [l for l in b if "isLandscapeDock" not in l]
            d = [(a, c) for a, c in zip(q(v[k]), q(n[k])) if a != c]
            comprobar(f"de pie, las {len(v[k])} medidas son las mismas", len(q(v[k])) == len(q(n[k])) > 50 and not d, str(d[:6]))
        elif k.startswith("nodos"):
            d = [x for x in v[k] if x not in n[k]] + [x for x in n[k] if x not in v[k]]
            comprobar(f"de pie, {k}: {len(v[k])} cosas en el mismo lugar", len(v[k]) > 3 and not d, str(d[:6]))
        else:
            a, b = Image.open(v[k]).convert("RGB"), Image.open(n[k]).convert("RGB")
            caja = (0, alto_estado + 4, W, H); d = ImageChops.difference(a.crop(caja), b.crop(caja)).convert("L").point(lambda p: 255 if p > 24 else 0)
            m = sum(d.histogram()[128:]); bb = d.getbbox()
            comprobar(f"de pie, {k} se ve igual", m < W * H * .0004, f"{m} puntos distintos {bb}")
            if m >= W * H * .0004: achicar(v[k], "main_" + k, 320); achicar(n[k], "nuevo_" + k, 320)


def widget():
    f = f"/data/data/{P}/shared_prefs/launcher_xiaomi_bar_widgets.xml"
    sh(f"appwidget grantbind --package {P} --user 0"); inicio(3)
    sh(f"am start -n {P}/app.lawnchair.nova.BarWidgetActivity --es slot dock --ecn provider com.freddzen.luna/prueba.Barra"); time.sleep(4); print(sh(f"cat {f}")[-160:]); inicio(2)


def trabajo():
    """Un perfil de trabajo, para ver sus pestañas y el botón de pausar."""
    x = sh("pm create-user --profileOf 0 --managed Trabajo"); m = re.search(r"id (\d+)", x); print(x.strip()[-120:])
    if not m: return False
    u = m[1]; sh(f"am start-user -w {u}", t=90)
    for a in ("ala", "alba", "alto", "alta", "mar", "mes", "mil"): sh(f"pm install-existing --user {u} prueba.{a}")
    sh(f"settings put --user {u} secure user_setup_complete 1"); time.sleep(4); return True


CLAVES = ("isLandscapeDock", "isLandscape:", "mInsets", "iconSizePx", "cellWidthPx", "cellHeightPx", "hotseatBarSizePx", "hotseatCellHeightPx", "hotseatQsbWidth", "numShownAllAppsColumns", "allAppsCellHeightPx", "allAppsIconSizePx", "workspacePadding", "folderCellHeightPx", "getCellSize", "hotseatBarPadding", "1 dp", "h:", "w:")


def acostado(que, r=1, ancho=1000):
    girar(r); inicio(2.5); b = dp_de(que, True); claves(b, *CLAVES); fotos(que, ancho)
    if API >= 30:
        for t, c, o in nodos(que):
            if t: print(f"   {t[:26]:28}{c[:20]:22}{[round(int(v) * 160 / D) for v in re.findall(r'-?[0-9]+', o)]}")
    comprobar("el dock va abajo en " + que, any("isLandscapeDock:true" in l for l in b) or "main" in que)

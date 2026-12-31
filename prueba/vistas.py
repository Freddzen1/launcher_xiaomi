"""Las vistas acostadas del nuevo: inicio, cajón, búsqueda, carpetas, arrastrar y páginas."""
exec(compile(open(f"{AQUI}/acostado.py").read(), "acostado", "exec"))
sh("cmd overlay enable-exclusive --category com.android.internal.display.cutout.emulation.hole"); time.sleep(3)
hay_trabajo = trabajo()
ajustar(pref_workspaceRows=5, pref_workspaceColumns=4, pref_hotseatColumns=4, pref_allowRotation=True); almacen(home_icon_size_factor=1.5, show_icon_labels_on_home_screen=False); arrancar(8); llenar(); arrancar(8)
for a in ("ala", "alba", "alto", "mar", "mes", "mil", "tienda", "cinco"): sh(f"am start -n prueba.{a}/prueba.Pantalla"); time.sleep(1.2)
widget(); inicio(3)
paso("acostado"); acostado("acostado", 1, 1300); acostado("acostado_al_reves", 3)
girar(1); inicio(2); deslizar(True); time.sleep(1); fotos("cajon_acostado", 1300)
if API >= 30:
    for t, c, o in nodos("cajón"): print(f"   {t[:26]:28}{c[:20]:22}{[round(int(v) * 160 / D) for v in re.findall(r'-?[0-9]+', o)]}")
subir_lista(True); fotos("cajon_acostado_abajo", 800); inicio(2)
girar(3); inicio(2); deslizar(True); fotos("cajon_al_reves", 900); inicio(2); girar(1); inicio(2)
deslizar(True)
if hay_trabajo:
    sh(f"input swipe {H * 7 // 10} {W * 8 // 10} {H * 2 // 10} {W * 8 // 10} 250"); time.sleep(3); fotos("cajon_trabajo", 1000)
inicio(2); deslizar(True); sh(f"input tap {H // 2} {alto_estado + dp(34)}"); time.sleep(3); sh("input text zorro"); time.sleep(3); fotos("buscar_acostado", 1000); sh("input keyevent BACK"); time.sleep(1); fotos("buscar_sin_teclado", 1000)
paso("carpeta, arrastrar y páginas"); inicio(2); inicio(2); b = dp_de("celdas", True)
P0 = [n for n in nodos("carpetas") if n[0].startswith("Folder") or "carpeta" in n[0].lower() or "Juegos" in n[0]] if API >= 30 else []
print(P0)
for k, (t, c, o) in enumerate(P0[:2]):
    x0, y0, x1, y1 = map(int, re.findall(r"-?\d+", o)); sh(f"input tap {(x0 + x1) // 2} {(y0 + y1) // 2}"); time.sleep(2.5); fotos(f"carpeta_{k + 1}", 900); sh("input keyevent BACK"); time.sleep(1.5); inicio(1)
inicio(1); A0 = [n for n in nodos("apps") if n[1] == "TextView" and n[0] in ("Zorro ala", "Zebra mil")] if API >= 30 else []
print(A0)


def arrastrar(o, x2, y2, nombre):
    x0, y0, x1, y1 = map(int, re.findall(r"-?\d+", o)); x, y = (x0 + x1) // 2, (y0 + y1) // 2
    sh(f"input motionevent DOWN {x} {y}; sleep 1.2; " + " ".join(f"input motionevent MOVE {x + (x2 - x) * i // 6} {y + (y2 - y) * i // 6};" for i in range(1, 7))); time.sleep(1.5); fotos(nombre, 900); sh(f"input motionevent UP {x2} {y2}"); time.sleep(2.5); fotos(nombre + "_soltado", 800); inicio(1)


if A0:
    # Un ícono encima de otro del dock hace una carpeta; uno del dock vuelve a la pantalla.
    arrastrar(A0[0][2], H * 45 // 100, W // 2, "arrastrando")
    d = [n for n in nodos("dock") if n[0] == "Zebra mil"]; print(d)
    if d: arrastrar(d[-1][2], H * 6 // 10, W * 45 // 100, "del_dock")
deslizar(True); c = [n for n in nodos("cajón") if n[0] == "Cámara"] if API >= 30 else []
if c: arrastrar(c[-1][2], H * 45 // 100, W * 4 // 10, "del_cajon")
inicio(2); sh(f"input swipe {H * 8 // 10} {W // 2} {H * 2 // 10} {W // 2} 250"); time.sleep(2.5); fotos("pagina_2", 700); inicio(2); inicio(1)
sh(f"input motionevent DOWN {H * 8 // 10} {W // 2}; " + " ".join(f"input motionevent MOVE {H * 8 // 10 - H * i // 20} {W // 2};" for i in range(1, 9))); time.sleep(.5); fotos("entre_paginas", 900); sh(f"input motionevent UP {H * 4 // 10} {W // 2}"); time.sleep(2.5)
# Al revés (escritura de derecha a izquierda) la barra va a la izquierda: el mismo camino que si se cambia de lado.
girar(1); sh("settings put global debug.force_rtl 1; setprop debug.force_rtl 1; cmd uimode night no; sleep 2; cmd uimode night yes"); time.sleep(3); arrancar(8); inicio(2); fotos("barra_al_otro_lado", 900)
if API >= 30: print([(t, o) for t, c, o in nodos("al otro lado") if t in ("Buscar", "Luna", "Zebra mar", "Tienda")])

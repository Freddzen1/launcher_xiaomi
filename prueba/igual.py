"""De pie todo igual que en main, y las vistas acostadas."""
exec(compile(open(f"{AQUI}/acostado.py").read(), "acostado", "exec"))
sh("cmd overlay enable-exclusive --category com.android.internal.display.cutout.emulation.hole"); time.sleep(3)
paso("con el de main"); hay_trabajo = trabajo()
if not poner(VIEJO): sys.exit("no entró el de main")
ajustar(pref_workspaceRows=5, pref_workspaceColumns=4, pref_hotseatColumns=4, pref_allowRotation=True); almacen(home_icon_size_factor=1.5, show_icon_labels_on_home_screen=False); arrancar(8); llenar(); arrancar(8)
for a in ("ala", "alba", "alto", "mar", "mes", "mil", "tienda", "cinco"): sh(f"am start -n prueba.{a}/prueba.Pantalla"); time.sleep(1.2)
widget(); inicio(3); deslizar(False); inicio(2)
viejo = de_pie("main"); achicar(viejo["inicio"], "main_de_pie", 320); achicar(viejo["cajon"], "main_de_pie_cajon", 320)
girar(1); inicio(2); fotos("main_acostado", 700); girar(0)
paso("con el nuevo")
if not poner(APK): sys.exit("no entró el nuevo")
arrancar(8); deslizar(False); inicio(2); nuevo = de_pie("nuevo"); achicar(nuevo["inicio"], "nuevo_de_pie", 320); achicar(nuevo["cajon"], "nuevo_de_pie_cajon", 320); comparar(viejo, nuevo)
paso("acostado"); acostado("acostado", 1, 1300); acostado("acostado_al_reves", 3)
girar(1); inicio(2); deslizar(True); time.sleep(1); fotos("cajon_acostado", 1300)
if API >= 30:
    for t, c, o in nodos("cajón"): print(f"   {t[:26]:28}{c[:20]:22}{[round(int(v) * 160 / D) for v in re.findall(r'-?[0-9]+', o)]}")
sh(f"input swipe {H // 2} {W * 8 // 10} {H // 2} {W * 4 // 10} 700"); time.sleep(2); fotos("cajon_acostado_abajo", 800); inicio(2)
deslizar(True)
if hay_trabajo:
    sh(f"input swipe {H * 7 // 10} {W * 8 // 10} {H * 2 // 10} {W * 8 // 10} 250"); time.sleep(3); fotos("cajon_trabajo", 1000)
inicio(2); deslizar(True); sh(f"input tap {H // 2} {alto_estado + dp(34)}"); time.sleep(3); sh("input text zorro"); time.sleep(3); fotos("buscar_acostado", 1000); sh("input keyevent BACK"); time.sleep(1); fotos("buscar_sin_teclado", 1000)
paso("carpeta, arrastrar y páginas"); inicio(2); inicio(2); b = dp_de("celdas")
P0 = [n for n in nodos("carpetas") if n[0].startswith("Folder") or "carpeta" in n[0].lower() or "Juegos" in n[0]] if API >= 30 else []
print(P0)
for k, (t, c, o) in enumerate(P0[:2]):
    x0, y0, x1, y1 = map(int, re.findall(r"-?\d+", o)); sh(f"input tap {(x0 + x1) // 2} {(y0 + y1) // 2}"); time.sleep(2.5); fotos(f"carpeta_{k + 1}", 900); sh("input keyevent BACK"); time.sleep(1.5); inicio(1)
A0 = [n for n in nodos("apps") if n[1] == "TextView" and n[0]] if API >= 30 else []
print(A0[:30])
if A0:
    x0, y0, x1, y1 = map(int, re.findall(r"-?\d+", A0[1][2])); x, y = (x0 + x1) // 2, (y0 + y1) // 2
    sh(f"input motionevent DOWN {x} {y}; sleep 1.2; " + " ".join(f"input motionevent MOVE {x + (H // 2 - x) * i // 6} {y + (W // 2 - y) * i // 6};" for i in range(1, 7))); time.sleep(1.5); fotos("arrastrando", 900)
    # Al dock, entre el segundo y el tercero, y se suelta; después se vuelve a poner donde estaba.
    sh(f"input motionevent MOVE {x} {y}; sleep 1; input motionevent UP {x} {y}"); time.sleep(2.5); fotos("soltado", 700)
sh(f"input motionevent DOWN {H * 8 // 10} {W // 2}; " + " ".join(f"input motionevent MOVE {H * 8 // 10 - H * i // 20} {W // 2};" for i in range(1, 9))); time.sleep(.5); fotos("entre_paginas", 900); sh(f"input motionevent UP {H * 4 // 10} {W // 2}"); time.sleep(2.5); fotos("pagina_2", 700)
paso("de pie otra vez"); girar(0); inicio(2); inicio(2); otra = de_pie("otra_vez"); comparar(viejo, otra)

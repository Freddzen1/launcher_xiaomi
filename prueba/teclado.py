"""Tocar la barra del cajón y escribir, acostado y de pie, con el de main y el nuevo."""
exec(compile(open(f"{AQUI}/acostado.py").read(), "acostado", "exec"))
sh("cmd overlay enable-exclusive --category com.android.internal.display.cutout.emulation.hole"); time.sleep(3)
ajustar(pref_workspaceRows=5, pref_workspaceColumns=4, pref_hotseatColumns=4, pref_allowRotation=True); arrancar(6)


trabajo(); arrancar(8)


def ver(quien):
    if not poner(VIEJO if quien == "main" else APK): return
    arrancar(8)
    for r, a in ((1, True), (0, False)):
        n = f"{quien}_{'acostado' if a else 'de_pie'}"; paso(n); girar(r); inicio(2); deslizar(a); print("abierto:", estado())
        w = H if a else W; h = W if a else H
        sh(f"input swipe {w * 7 // 10} {h * 8 // 10} {w * 2 // 10} {h * 8 // 10} 250"); time.sleep(2.5); fotos(n + "_0_trabajo", 500); inicio(2); print("antes:", estado()); deslizar(a); print("otra vez:", estado())
        b = [x for x in pantalla() if P in x.get("package", "") and "EditText" in x.get("class", "")]; print([(x.get("bounds"), x.get("focused")) for x in b])
        adb("logcat", "-c"); w = H if a else W
        x0, y0, x1, y1 = map(int, re.findall(r"-?\d+", b[0].get("bounds"))); print("toco en", (x0 + x1) // 2, (y0 + y1) // 2); sh(f"input tap {(x0 + x1) // 2} {(y0 + y1) // 2}"); time.sleep(1); print("al segundo:", estado()); time.sleep(2); print("a los tres:", estado(), "con foco" if any(x.get("focused") == "true" for x in pantalla() if "EditText" in x.get("class", "")) else "SIN FOCO"); fotos(n + "_2_teclado", 600)
        sh("input text zorro"); time.sleep(2.5); print("escrito:", estado()); fotos(n + "_3_escrito", 600)
        print("\n".join(l[:220] for l in adb("logcat", "-d", "-v", "time").splitlines() if re.search(r"ImeTracker|InputMethodManager|START u0|ActivityTaskManager|WindowManager: .*(back|home)|GestureNav|lawnchair", l))[-5000:])
        sh("input keyevent BACK"); time.sleep(1.5); print("atrás:", estado()); inicio(1)


ver("main"); ver("nuevo")

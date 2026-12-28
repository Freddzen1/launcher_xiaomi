"""Cajón y búsqueda sobre fondos de pantalla oscuros, claros y medios, con y sin desenfoque."""
ajustar(themed_icons=True, drawer_themed_icons=True)
def mirar(n):
    cajon(); foto(f"{n}_cajon", 480); sh(f"input swipe {W // 2} {H * 80 // 100} {W // 2} {H * 45 // 100} 500"); time.sleep(1.5); foto(f"{n}_bajando", 480); inicio(2); cajon(); barra(); buscar("zorro"); foto(f"{n}_cinco", 480); buscar("como hago pan"); foto(f"{n}_pregunta"); buscar("zorro alb"); foto(f"{n}_una"); buscar("qxjwk", 2.5); foto(f"{n}_nada"); inicio(3); cierres(n)
for q in ("noche", "claro", "medio", "blanco"):
    paso("fondo " + q); fondo(q); foto(f"{q}_inicio", 480); mirar(q)
if API >= 31:
    paso("sin desenfoque"); sh("settings put global disable_window_blurs 1; wm disable-blur 1"); time.sleep(3); print(desenfoque())
    for q in ("noche", "claro"): fondo(q); mirar("sin_" + q)
    paso("vuelve el desenfoque"); sh("settings put global disable_window_blurs 0; wm disable-blur 0"); time.sleep(3); print(desenfoque()); fondo("noche"); cajon(); foto("vuelve_cajon", 480)
if API >= 30:
    paso("abrir y cerrar"); fondo("noche")
    sh("settings put global animator_duration_scale 6"); tira("abre", f"am start -a android.intent.action.ALL_APPS -n {P}/app.lawnchair.LawnchairLauncher", 6); tira("cierra", "input keyevent HOME", 6); cierres("abrir y cerrar")

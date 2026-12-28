paso("1. Recién instalado, sin permisos, sin internet y sin ninguna de las apps")
sh("svc wifi disable; svc data disable")
instalar(); foto("1_inicio"); arriba("1_arriba"); medidas(); espera("recién instalado", "Buenas noches"); cierres("recién instalado")
ajustes(6); foto("1_ajustes"); print(textos()); cierres("ajustes sin nada")

paso("2. Con internet, ciudad y nombre")
sh("svc wifi enable; svc data enable"); time.sleep(5)
guardar(user_name="Prueba", **CIUDAD); time.sleep(4)
arriba("2_saludo"); espera("saludo", "Prueba"); cierres("clima y saludo")

paso("3. Las apps de mentira, sin permiso para widgets")
apps(); orden("com.whatsapp", "avisos", 2); orden("com.twitter.android", "avisos", 5); orden("prueba.musica", "musica")
guardar(user_name="Prueba"); arriba("3_musica"); espera("música", "Vuelo nocturno"); medidas(); deslizar(2); arriba("3_fecha")
espera("avisos", "2", "5"); print("¿sale el texto de un aviso?", "Secreto" in " ".join(textos())); cierres("música y avisos")

paso("4. El permiso de Android para los widgets, desde los ajustes")
ajustes(); foto("4_ajustes"); print(textos())
if tocar("Clima", 5):
    foto("4_pregunta"); tocar("Continuar", 3); foto("4_android"); print(textos())
    for boton in ("Crear", "CREAR", "Create", "CREATE", "Permitir", "Aceptar"):
        if any(boton == n.get("text") for n in pantalla()): tocar(boton, 3); break
foto("4_despues"); print(textos()); cierres("permiso de widgets")
sh(f"appwidget grantbind --package {P} --user 0")
inicio(9); arriba("4_inicio"); print(textos(170 * D // 160)); deslizar(2); arriba("4_fecha"); print(textos(170 * D // 160)); cierres("números de verdad")

paso("5. Quitar permisos y apps con todo prendido, y sin internet")
evento(); guardar(user_name="Prueba", on_traffic=True, on_sun=True, on_alarm=True, on_notices=True, notices_package="com.twitter.android", gmail_account="prueba@example.com", **CIUDAD, **ids())
arriba("5_todo"); print(textos(170 * D // 160)); cierres("todo prendido")
sh("svc wifi disable; svc data disable"); sh(f"cmd notification disallow_listener {ESCUCHA}", check=True)
sh(f"pm revoke {P} android.permission.READ_CALENDAR"); time.sleep(3); inicio(5); arriba("5_sin_permisos"); print(textos(170 * D // 160)); cierres("quitar permisos")
for a in APPS: adb("uninstall", a[:-4])
time.sleep(3); inicio(4); arriba("5_sin_apps"); print(textos(170 * D // 160)); cierres("quitar apps")
ajustes(); foto("5_ajustes"); cierres("ajustes sin apps")

paso("6. Volver al anterior y otra vez al propio")
tocar("Tarjetas", 1)
for _ in range(4): sh(f"input swipe {W // 2} {H * 3 // 4} {W // 2} {H // 5} 200")
time.sleep(1); foto("6_abajo")
if tocar("Propio", 2):
    foto("6_elegir"); tocar("Lawnchair", 3); inicio(5); foto("6_anterior"); cierres("volver al de Lawnchair")
    ajustes(); print(textos())
    if tocar("Lawnchair", 2): tocar("Propio", 3)
    inicio(5); foto("6_propio"); cierres("volver al propio")

paso("7. Mantener presionado")
y = renglon(); sh(f"input swipe {W // 2} {y} {W // 2} {y} 900"); time.sleep(2); foto("7_presionado"); print(textos()); sh("input keyevent BACK"); cierres("mantener presionado")

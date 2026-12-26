"""Enter, tocar, dejar apretado, arrastrar, cerrar deslizando, sin internet y con la barra cambiada."""
ajustar(themed_icons=True, drawer_themed_icons=False)
paso("Enter abre la primera"); cajon(); barra(); buscar("zorro"); foto("color"); sh("input keyevent 66"); time.sleep(2.5)
comprobar("Enter abre una app de Zorro", "prueba." in activa(), activa()); cierres("Enter")
paso("tocar la segunda"); inicio(); cajon(); barra(); buscar("zebra"); foto("antes_de_tocar")
sh(f"input tap {W * 70 // 100} {alto_estado + dp(8 + 60 + 12 + 48)}"); time.sleep(2.5)
comprobar("tocar la tarjeta de al lado abre su app", "prueba." in activa(), activa()); cierres("tocar")
paso("acceso directo"); inicio(); cajon(); barra(); buscar("zorro alb")
foto("acceso_antes")
sh(f"input tap {W * 82 // 100} {alto_estado + dp(8 + 60 + 12 + 118 + 21)}"); time.sleep(2.5)
if "prueba.alba" not in activa():
    foto("acceso_despues"); medidas("acceso"); time.sleep(6); foto("acceso_luego")
    print(sh("logcat -d -v brief | grep -iE 'shortcut|ItemClick|launcher.*(W|E)/' | tail -25"))
comprobar("el acceso directo abre", "prueba.alba" in activa(), activa()); cierres("acceso directo")
for texto, esperada in (("zebra%smil", "prueba.mil"), ("zorro%sci", "prueba.cinco"), ("como%shago%span", "luna")):
    paso("Enter sin esperar: " + texto.replace("%s", " ")); inicio(); cajon(); barra(); borrar()
    sh(f"input text {texto}; input keyevent 66"); time.sleep(4)
    comprobar("Enter sin esperar abre " + esperada, esperada in activa(), activa()); cierres("Enter sin esperar")
paso("Enter con pregunta"); inicio(); cajon(); barra(); buscar("como hago pan"); sh("input keyevent 66"); time.sleep(2.5)
comprobar("la pregunta va a Luna", "luna" in activa() or "luna" in sh("logcat -d -s prueba:I").lower(), activa()); cierres("Luna")
paso("Enter sin resultados"); inicio(3); cajon(); barra(); sh("svc wifi disable; svc data disable"); time.sleep(3)
buscar("qxjwk", 2.5); foto("sin_internet"); sh("input keyevent 66"); time.sleep(3)
comprobar("Enter busca en la web si no hay nada", P + "/" not in activa(), activa()); cierres("sin internet")
sh("svc wifi enable; svc data enable")
paso("más apps y ajustes"); inicio(3); cajon(); barra(); buscar("qxjwk", 3); foto("botones")
if API >= 30:
    for texto, quien in (("Buscar más apps", "prueba.tienda"), ("Ajustes de la búsqueda", "PreferenceActivity")):
        nodo = [n for n in pantalla() if texto in (n.get("text"), n.get("content-desc"))]
        if not nodo: comprobar("sale el botón " + texto, False); continue
        a = list(map(int, re.findall(r"\d+", nodo[0].get("bounds")))); sh(f"input tap {(a[0] + a[2]) // 2} {(a[1] + a[3]) // 2}"); time.sleep(3)
        comprobar(texto + " abre lo suyo", quien in activa(), activa()); cierres(texto)
        inicio(3); cajon(); barra(); buscar("qxjwk", 3)
paso("dejar apretado"); inicio(3); cajon(); barra(); buscar("zebra")
x, y = W * 70 // 100, alto_estado + dp(8 + 60 + 12 + 48)
sh(f"input swipe {x} {y} {x} {y} 900"); time.sleep(1.5); foto("menu"); cierres("menú")
paso("arrastrar al inicio"); inicio(3); cajon(); barra(); buscar("zebra")
if API >= 30:
    sh(f"input motionevent DOWN {x} {y}; sleep 1; " + " ".join(f"input motionevent MOVE {x - (x - W // 2) * i // 6} {y + (H // 2 - y) * i // 6};" for i in range(1, 7)))
    time.sleep(1.5); foto("arrastrando"); sh(f"input motionevent UP {W // 2} {H // 2}")
else:
    sh(f"input draganddrop {x} {y} {W // 2} {H // 2} 2500")
time.sleep(2); foto("en_el_inicio"); cierres("arrastrar")
paso("cerrar deslizando"); inicio(3); cajon()
if API >= 30:
    yy = alto_estado + dp(38)
    sh(f"input motionevent DOWN {W // 2} {yy}; " + " ".join(f"input motionevent MOVE {W // 2} {yy + dp(30) * i};" for i in range(1, 6)))
    time.sleep(.6); foto("bajando"); sh(f"input motionevent MOVE {W // 2} {H * 3 // 4}; input motionevent UP {W // 2} {H * 3 // 4}"); time.sleep(1.5); foto("cerrado")
cierres("cerrar")
paso("girado"); ajustar(pref_allowRotation=True, drawer_themed_icons=True)
sh("settings put system accelerometer_rotation 0; settings put system user_rotation 1"); time.sleep(4)
sh(f"am start -a android.intent.action.ALL_APPS -n {P}/app.lawnchair.LawnchairLauncher"); time.sleep(3); foto("girado_cajon", 640)
sh(f"input tap {H // 2} {dp(24 + 38)}"); time.sleep(2); escribir("zorro", 3); foto("girado", 640)
sh(f"input swipe {H // 2} {W * 45 // 100} {H // 2} {W * 40 // 100} 400"); time.sleep(2); foto("girado_sin_teclado", 640)
sh("settings put system user_rotation 0"); time.sleep(4); foto("de_vuelta"); cierres("girar")

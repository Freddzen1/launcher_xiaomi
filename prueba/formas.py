"""Cada datito con su forma: todas las páginas, los números largos, el cuadrito desde su forma nueva y los ajustes."""
exec(compile(open(f"{AQUI}/evento.py").read().split("\ninstalar();")[0], "evento", "exec"))
TODO = ("weather", "whatsapp", "telegram", "outlook", "gmail", "twitter", "calls", "sms", "sun", "alarm")


def hoja(nombre, ancho=900): foto(nombre, (0, 0, 1, 175 * D / 160 / H), ancho)


def paginas(nombre, tope=7):
    vistos = []
    for i in range(tope):
        t = [x.strip("«»") for x in textos(dp(190))]; hoja(f"{nombre}_{i + 1}"); print(f"{nombre} {i + 1}:", t); vistos += t
        medidas(); deslizar(1)
        if [x.strip("«»") for x in textos(dp(190))] == t: break
    return " | ".join(vistos)


instalar(); apps(); sh(f"appwidget grantbind --package {P} --user 0"); sh("settings put global auto_time 0")
orden("com.whatsapp", "avisos", 2); orden("com.twitter.android", "avisos", 5); orden("com.twitter.android", "fondo"); orden("prueba.musica", "perdida", 150)
sh("am start -a android.intent.action.SET_ALARM --ei android.intent.extra.alarm.HOUR 6 --ei android.intent.extra.alarm.MINUTES 30 --ez android.intent.extra.alarm.SKIP_UI true"); time.sleep(4)
print(adb("emu", "sms", "send", "5551234", "hola")); time.sleep(3)
CALENDARIO = calendario(); borrar(); sh(f"pm grant {P} android.permission.READ_CALENDAR"); inicio(4); cierres("arranque")

paso("1. Todos los datitos")
crear("Calculo", 35 * 60, "Aula virtual"); caso(cuentas=TODO); foto("1_pantalla", ancho=480); v = paginas("1_pagina")
for f in ("°", "Calculo en", "WhatsApp", "Telegram", "Outlook", "Gmail", "99+", "X,", "6:30"):
    if f not in v: fallas.append(f"no salió «{f}»")
cierres("todos")

paso("2. El cuadrito desde su forma nueva")
caso(cuentas=("weather", "whatsapp", "twitter")); hoja("2_cerrada")
for q, c in (("tocar afuera", fuera), ("atrás", lambda: sh("input keyevent BACK")), ("inicio", lambda: inicio(1))): abre(q, "Calculo", "Aula virtual"); hoja(f"2_abierta_{q.split()[0]}"); c(); cerrado(q)
hoja("2_cerrada_otra_vez"); g = galleta(); velocidad(8)
if g: rafaga("2_abre", 7, f"input tap {g[0]} {g[1]}"); time.sleep(4); rafaga("2_cierra", 5, "input tap %d %d" % LEJOS()); time.sleep(4)
velocidad(1); cierres("cuadrito")

paso("3. Con música, la linterna y letra grande")
orden("prueba.musica", "musica", t="Vuelo nocturno"); caso(tarjetas=("calendar", "music")); hoja("3_musica"); abre("con música", "Calculo"); hoja("3_musica_abierta"); fuera(); cerrado("con música"); orden("prueba.musica", "nada")
orden("com.twitter.android", "linterna"); caso(tarjetas=("torch",)); hoja("3_linterna"); print(textos(dp(190))); orden("com.twitter.android", "linterna", 0)
orden("prueba.musica", "perdida", 150); sh("settings put system font_scale 1.3"); time.sleep(4); caso(cuentas=TODO); paginas("3_letra_grande"); sh("settings put system font_scale 1.0"); time.sleep(4); cierres("otras")

paso("4. Los ajustes y el Clásico")
caso("CLASSIC", cuentas=TODO); hoja("4_clasico"); caso(cuentas=TODO); ajustes(4); foto("4_tarjetas", ancho=480)
if tocar("Datitos", 2, exacto=True):
    for i in range(3): sh(f"input swipe {W // 2} {H * 80 // 100} {W // 2} {H * 35 // 100} 500"); time.sleep(1.5); foto(f"4_datitos_{i + 1}", ancho=480)
cierres("ajustes")

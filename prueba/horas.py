"""Las horas de cinco letras dentro de su forma, y el cuadrito junto a ellas."""
exec(compile(open(f"{AQUI}/formas.py").read().split("\ninstalar();")[0], "formas", "exec"))
instalar(); apps(); sh(f"appwidget grantbind --package {P} --user 0"); orden("com.twitter.android", "fondo"); orden("com.twitter.android", "avisos", 5); orden("prueba.musica", "perdida", 150)
sh("am start -a android.intent.action.SET_ALARM --ei android.intent.extra.alarm.HOUR 18 --ei android.intent.extra.alarm.MINUTES 28 --ez android.intent.extra.alarm.SKIP_UI true"); time.sleep(4); inicio(4)
paso("Horas largas"); CIUDAD = dict(place_name="Honolulu", place_latitude=21.3, place_longitude=-157.8)
for e, n in (("1.0", "normal"), ("1.3", "grande")):
    sh(f"settings put system font_scale {e}"); time.sleep(4); caso(tarjetas=(), cuentas=("sun", "alarm", "calls", "twitter")); v = paginas(f"5_{n}")
    if "18:28" not in v: fallas.append("no salió la alarma")
sh("settings put system font_scale 1.0"); cierres("horas")

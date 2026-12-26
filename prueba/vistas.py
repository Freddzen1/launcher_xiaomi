"""El diseño Galletas con cada cosa que puede salir, y el Clásico para ver que sigue igual."""
KINDS = ["route", "torch", "calendar", "rain", "music", "greeting", "battery", "notices", "traffic", "google"]
CUENTAS = ["weather", "whatsapp", "telegram", "outlook", "gmail", "twitter", "calls", "sms", "sun", "alarm"]
instalar(); apps(); sh(f"appwidget grantbind --package {P} --user 0"); evento(25)
orden("com.whatsapp", "avisos", 2); orden("com.twitter.android", "avisos", 5); orden("com.twitter.android", "fondo")
inicio(6); print("widgets escondidos:", ids()); cierres("arranque")
hora = int(time.time()) // 3600 * 3600
CLIMA = '{"at":%d,"current":{"temperature_2m":17,"weather_code":2,"is_day":1},"hourly":{"time":[%s],"precipitation_probability":[%s]}}' % (
    int(time.time() * 1000), ",".join(str(hora + h * 3600) for h in range(24)), ",".join("70" if h in (2, 3) else "10" for h in range(24)))


def ver(nombre, solo, *frases, d="EXPRESSIVE", cuentas=("weather", "twitter", "whatsapp"), nombre_="", **mas):
    v = {**{f"on_{k}": k in solo for k in KINDS}, **{f"on_{k}": k in cuentas for k in CUENTAS}}
    guardar(design=d, user_name=nombre_, **{**v, **ids(), **CIUDAD, "weather": CLIMA, "weather_place": "40.42,-3.70", "gmail_account": "prueba@example.com", **mas})
    n = f"{nombre}_{d[:3].lower()}"; arriba(n); print("===", n); medidas(); espera(n, *frases); cierres(n)


HOLA = "Buen"
paso("Galletas")
ver("1_dos", ["greeting"], HOLA, "21", "5"); foto("1_pantalla", ancho=480)
ver("1b_nombre", ["greeting"], "Jhonatan", nombre_="Jhonatan")
orden("prueba.musica", "musica"); ver("2_disco", ["greeting", "music"], HOLA, "21", "Vuelo nocturno"); deslizar(1); arriba("2_disco_pagina_2"); print(textos(170 * D // 160))
ver("2b_disco_solo", ["greeting", "music"], "Vuelo nocturno", cuentas=()); orden("prueba.musica", "nada")
ver("3_clase", ["greeting", "calendar"], HOLA, "Calculo en")
orden("com.google.android.apps.maps", "ruta"); ver("4_ruta", ["greeting", "route"], "450 m"); orden("com.google.android.apps.maps", "nada")
orden("com.twitter.android", "linterna"); ver("5_linterna", ["greeting", "torch"]); orden("com.twitter.android", "linterna", 0)
ver("6_lluvia", ["greeting", "rain"], "Lluvia probable")
sh("dumpsys battery unplug; dumpsys battery set level 12"); ver("8_bateria", ["greeting", "battery"], "12"); sh("dumpsys battery reset")
ver("9_google", ["greeting", "google"], "21"); deslizar(1); arriba("9_google_2"); print(textos(170 * D // 160))
ver("10_avisos", ["greeting", "notices"], notices_package="com.twitter.android"); deslizar(1); arriba("10_avisos_2")
ver("11_vacio", ["greeting"], HOLA, cuentas=()); ver("11b_solo_fecha", [], cuentas=()); ver("11c_sin_saludo", [], "21", "5")
ver("12_sol", ["greeting"], cuentas=("weather", "sun", "outlook", "gmail", "telegram")); deslizar(1); arriba("12_sol_2"); deslizar(1); arriba("12_sol_3")
sh("settings put system font_scale 1.3"); ver("13_letra_grande", ["greeting"], HOLA, "21"); ver("13b_letra_clase", ["greeting", "calendar"], "Calculo"); sh("settings put system font_scale 1.0")
sh(f"appwidget revokebind --package {P} --user 0"); 
paso("Clásico")
orden("prueba.musica", "musica"); ver("20_musica", ["music"], "Vuelo nocturno", d="CLASSIC"); orden("prueba.musica", "nada")
ver("21_saludo", ["greeting"], "Prueba", d="CLASSIC", nombre_="Prueba", greeted="x"); ver("22_datos", [], "21", d="CLASSIC")

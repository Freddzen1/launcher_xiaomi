KINDS = ["route", "torch", "calendar", "rain", "music", "greeting", "battery", "notices", "traffic", "google"]
instalar(); apps(); sh(f"appwidget grantbind --package {P} --user 0"); evento(25)
orden("com.whatsapp", "avisos", 2); orden("com.twitter.android", "avisos", 5); orden("com.twitter.android", "fondo")
inicio(6); print("widgets escondidos:", ids()); cierres("arranque")
hora = int(time.time()) // 3600 * 3600
CLIMA = '{"at":%d,"current":{"temperature_2m":17,"weather_code":2,"is_day":1},"hourly":{"time":[%s],"precipitation_probability":[%s]}}' % (
    int(time.time() * 1000), ",".join(str(hora + h * 3600) for h in range(24)), ",".join("70" if h in (2, 3) else "10" for h in range(24)))


def ver(diseno, nombre, solo, *frases, **mas):
    v = {f"on_{k}": k in solo for k in KINDS}
    guardar(design=diseno, user_name="Prueba", **{**v, **ids(), **CIUDAD, "weather": CLIMA, "weather_place": "40.42,-3.70", "gmail_account": "prueba@example.com", **mas})
    n = f"{nombre}_{diseno[:3].lower()}"; arriba(n); print("===", n); medidas(); espera(n, *frases); cierres(n)


for d in ("CLASSIC", "EXPRESSIVE"):
    paso(d)
    ver(d, "1_contadores", [], "3", "4", "12", "21")
    ver(d, "2_calendario", ["calendar"], "Calculo en")
    orden("prueba.musica", "musica"); ver(d, "3_musica", ["music"], "Vuelo nocturno"); orden("prueba.musica", "nada")
    orden("com.google.android.apps.maps", "ruta"); ver(d, "4_ruta", ["route"], "450 m"); orden("com.google.android.apps.maps", "nada")
    orden("com.twitter.android", "linterna"); ver(d, "5_linterna", ["torch"]); orden("com.twitter.android", "linterna", 0)
    ver(d, "6_lluvia", ["rain"], "Lluvia probable")
    ver(d, "7_saludo", ["greeting"], "Prueba", greeted="x")
    sh("dumpsys battery unplug; dumpsys battery set level 12"); ver(d, "8_bateria", ["battery"], "12"); sh("dumpsys battery reset")
    ver(d, "9_google", ["google"], "21")
    y = renglon()
    for i in range(2): deslizar(1, y); arriba(f"9_google_{i + 1}_{d[:3].lower()}"); print(textos(170 * D // 160))
    ver(d, "10_avisos", ["notices"], notices_package="com.twitter.android"); deslizar(2); arriba(f"10_avisos_1_{d[:3].lower()}")
    sh("settings put system font_scale 1.3"); ver(d, "11_letra_grande", ["calendar"], "Calculo"); sh("settings put system font_scale 1.0")
    ver(d, "12_entera", ["music", "greeting"], greeted="x"); foto(f"12_pantalla_{d[:3].lower()}", ancho=480); ajustes(); foto(f"12_ajustes_{d[:3].lower()}")

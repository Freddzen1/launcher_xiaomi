"""Con grupos en el cajón, carpetas y búsquedas recientes: cómo entra y sale el buscador."""
import json
tabs = json.dumps([{"id": 1, "title": "Juegos", "apps": []}, {"id": 2, "title": "Estudio", "apps": []}, {"id": 3, "title": "Redes", "apps": []}]).replace('"', "&quot;")
open("/tmp/t.xml", "w").write(f"<?xml version='1.0' encoding='utf-8' standalone='yes' ?>\n<map><string name=\"tabs\">{tabs}</string><boolean name=\"auto_folders\" value=\"true\" /></map>")
adb("push", "/tmp/t.xml", "/data/local/tmp/t.xml"); DIR = PREFS.rsplit("/", 1)[0]
sh(f"am force-stop {P}; cp /data/local/tmp/t.xml {DIR}/launcher_xiaomi_drawer.xml; chown $(stat -c %U:%G {DIR}) {DIR}/launcher_xiaomi_drawer.xml; chmod 660 {DIR}/launcher_xiaomi_drawer.xml; restorecon {DIR}/launcher_xiaomi_drawer.xml")
ajustar(themed_icons=True, drawer_themed_icons=True, pref_searchResultRecentSuggestion=True)
paso("cajón con grupos"); cajon(); foto("cajon")
paso("sin escribir"); barra(); foto("vacio"); cierres("vacío")
paso("entra"); tira("entra", "input text zorro"); foto("cinco")
paso("sale"); tira("sale", "input keyevent 67 67 67 67 67"); foto("borrado"); cierres("entrar y salir")
paso("la X"); buscar("zorro alb"); sh(f"input tap {W - dp(12 + 36)} {alto_estado + dp(38)}"); time.sleep(2); foto("equis")
paso("volver al cajón"); inicio(3); cajon(); foto("cajon_otra_vez"); cierres("volver")
paso("recientes"); barra(); buscar("zorro ala"); sh("input keyevent 66"); time.sleep(3); inicio(3); cajon(); barra(); time.sleep(1); foto("recientes"); medidas("recientes"); cierres("recientes")
paso("un grupo"); inicio(3); cajon(); sh(f"input tap {W * 37 // 100} {H * 29 // 100}"); time.sleep(2); foto("grupo"); cierres("grupo")
paso("con tilde"); inicio(3); cajon(); barra(); buscar("telef"); foto("tilde"); buscar("configuracion"); foto("tilde_entera"); cierres("tilde")
paso("oscuro entero"); ajustar(pref_drawerOpacity=1.0); cajon(); foto("cajon_entero"); barra(); buscar("zorro"); foto("cinco_entero"); cierres("entero")
paso("pestañas en claro"); ajustar(pref_drawerOpacity=0.5); sh("cmd uimode night no"); time.sleep(5); inicio(3); cajon(); foto("cajon_claro", 480); sh("cmd uimode night yes"); time.sleep(5); inicio(3); cajon(); foto("cajon_oscuro", 480); cierres("claro y oscuro")

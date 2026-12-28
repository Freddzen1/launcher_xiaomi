"""Enter apenas se termina de escribir, muchas veces, con la hora de cada cosa."""
ajustar(themed_icons=True, drawer_themed_icons=False)
bien = 0; veces = 0
def abrir():
    sh(f"am start -a android.intent.action.ALL_APPS -n {P}/app.lawnchair.LawnchairLauncher"); time.sleep(2.5)
for vuelta in range(5):
    for texto, esperada in (("zebra%smil", "prueba.mil"), ("zorro%sci", "prueba.cinco"), ("como%shago%span", "luna")):
        inicio(); abrir(); e = estado(); barra(); borrar(); adb("logcat", "-c")
        sh(f"log -t prueba 'escribo {texto}'; input text {texto}; log -t prueba enter; input keyevent 66"); time.sleep(4)
        a = activa(); ok = esperada in a; veces += 1; bien += ok
        print("bien" if ok else "FALLA", vuelta, texto, e, a[-60:])
        if not ok:
            foto(f"falla_{vuelta}_{esperada.split('.')[-1]}", 360)
            print("  escrito:", [x.get("text") for x in pantalla() if x.get("resource-id", "").endswith(":id/input")])
        print("\n".join("   " + l[6:200] for l in adb("logcat", "-d", "-v", "time", "prueba:V", "AllAppsSearchBarController:V", "ModelLoadedExtensions:V", "Choreographer:I", "*:S").splitlines() if "beginning" not in l)[:1500])
        sh("for p in prueba.mil prueba.cinco com.freddzen.luna; do am force-stop $p; done")
print(f"RESULTADO {bien} de {veces}"); cierres("enter")

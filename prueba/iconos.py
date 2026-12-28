"""La G, el micrófono y Lens: lisos, parejos y en su sitio, en el inicio, el cajón y la búsqueda."""
DS = f"/data/data/{P}/files/datastore/preferences.preferences_pb"
def campo(n, b): return bytes([n << 3 | 2, len(b)]) + b
def entrada(k, v): return campo(1, campo(1, k.encode()) + campo(2, (bytes([5 << 3 | 2, len(v)]) + v.encode()) if isinstance(v, str) else bytes([1 << 3, int(v)])))
if API < 30: print("Google de mentira:", poner(f"{DOBLES}/sin_google/com.google.android.googlequicksearchbox.apk"))
print(sh(f"ls -la /data/data/{P}/files/datastore/"))
open("/tmp/ds", "wb").write(adb("exec-out", "cat", DS, bytes_=True) + entrada("use_drawer_search_icon", True) + entrada("dock_search_bar_provider", "google"))
sh(f"am force-stop {P}"); adb("push", "/tmp/ds", "/data/local/tmp/ds")
sh(f"cp /data/local/tmp/ds {DS}; chown $(stat -c %U:%G {DS.rsplit('/', 1)[0]}) {DS}; chmod 600 {DS}; restorecon {DS}")
ajustar(themed_icons=True, drawer_themed_icons=True)
arriba = (0, alto_estado / H, 1, dp(76) / H)
def abajo(n):
    foto(f"{n}_inicio", 480); foto(f"{n}_barra", 1080, (0, .8, 1, .16))
def todo(n):
    fondo("noche"); abajo(n); cajon(); foto(f"{n}_cajon", 480); foto(f"{n}_arriba", 1080, arriba)
    barra(); foto(f"{n}_vacio", 1080, arriba); print("barra vacía:", [(x.get("text"), x.get("bounds")) for x in pantalla() if x.get("resource-id", "").endswith(":id/input")]); buscar("zorro"); foto(f"{n}_busca", 480); foto(f"{n}_escrito", 1080, arriba); foto(f"{n}_botones", 1080, (0, .4, 1, .3)); inicio(3); cierres(n)
paso("oscuro"); todo("oscuro"); medidas("inicio")
if API >= 30:
    for que, donde in (("Lens", "com.google.ar.lens"), ("voz|voice", "google")):
        inicio(2); n = [x for x in pantalla() if re.search(que, x.get("content-desc") or "", re.I) and P in x.get("package", "")]
        if not n: comprobar(f"está {que}", False); continue
        x0, y0, x1, y1 = map(int, re.findall(r"-?\d+", n[0].get("bounds"))); sh(f"input tap {(x0 + x1) // 2} {(y0 + y1) // 2}"); time.sleep(3)
        pide = "VOICE_COMMAND" in sh("logcat -d -s ActivityTaskManager:I | grep START | tail -4")
        comprobar(f"tocar {que} lo abre", donde in activa() or (donde == "google" and pide), activa()); cierres(que)
        sh("input keyevent HOME")
paso("claro"); sh("cmd uimode night no"); time.sleep(5); todo("claro"); sh("cmd uimode night yes"); time.sleep(5)
if API >= 31:
    paso("otro color"); sh("""settings put secure theme_customization_overlay_packages '{"android.theme.customization.system_palette":"1E8E5A","android.theme.customization.accent_color":"1E8E5A","android.theme.customization.color_source":"preset","android.theme.customization.theme_style":"TONAL_SPOT"}'"""); time.sleep(8); todo("verde")
paso("abrir y cerrar"); inicio(3); tira("abre", f"am start -a android.intent.action.ALL_APPS -n {P}/app.lawnchair.LawnchairLauncher", 5); cierres("abrir")

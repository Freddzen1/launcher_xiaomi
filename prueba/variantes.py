"""Otras formas de tener el launcher, acostado y de pie."""
exec(compile(open(f"{AQUI}/acostado.py").read(), "acostado", "exec"))
sh("cmd overlay enable-exclusive --category com.android.internal.display.cutout.emulation.hole"); time.sleep(3)


def ver(que, filas=5, cols=4, dock=4, lleno=True, prefs={}, **datos):
    paso(que); girar(0, 2); ajustar(pref_workspaceRows=filas, pref_workspaceColumns=cols, pref_hotseatColumns=dock, pref_allowRotation=True, **prefs); almacen(**datos); arrancar(6)
    if lleno: llenar(filas, cols, dock); arrancar(6)
    acostado(que.replace(" ", "_"), 1, 900); girar(0); inicio(2); fotos(que.replace(" ", "_") + "_de_pie", 260)


ver("barra normal", home_icon_size_factor=1.0, show_icon_labels_on_home_screen=True)
ver("cuatro filas con nombres", filas=4)
girar(1); inicio(1); deslizar(True); fotos("cajon_por_defecto", 1000); inicio(1)
ver("tres filas nombres en el dock", filas=3, cols=3, dock=3, enable_label_dock=True, home_icon_size_factor=1.5)
almacen(enable_label_dock=False); widget()
ver("seis filas y siete en el dock", filas=6, cols=5, dock=7, home_icon_size_factor=1.0, show_icon_labels_on_home_screen=False, drawer_columns=5)
girar(1); inicio(1); deslizar(True); fotos("cajon_de_cinco", 1000); inicio(1)
ver("dock de dos filas", dock=4, prefs=dict(pref_hotseatRows=2), home_icon_size_factor=1.5, drawer_columns=4)
ver("dock de dos paginas", dock=4, prefs=dict(pref_hotseatRows=1, pref_dockPages=2))
ver("con botones", dock=4, prefs=dict(pref_dockPages=1)); sh("cmd overlay enable-exclusive com.android.internal.systemui.navbar.threebutton"); time.sleep(5); arrancar(5); acostado("con_tres_botones", 1, 900); acostado("con_tres_botones_al_reves", 3, 700)
girar(1); deslizar(True); fotos("cajon_con_botones", 900); inicio(1)
sh("cmd overlay enable-exclusive com.android.internal.systemui.navbar.gestural"); time.sleep(4)
ver("sin barra", dock=5, hotseat_mode="disabled")

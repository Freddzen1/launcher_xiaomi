"""Con el tema claro y sin íconos temáticos; y con la barra del cajón escondida."""
ajustar(drawer_themed_icons=True)
paso("cajón claro"); cajon(); foto("cajon"); barra(); foto("vacio"); buscar("zorro"); foto("cinco"); medidas("cinco")
buscar("zorro alb"); foto("una"); buscar("como hago pan"); foto("pregunta"); buscar("qxjwk", 2.5); foto("nada"); buscar("25*4", 2.5); foto("cuenta"); buscar("wifi", 2.5); foto("wifi"); sh(f"input swipe {W // 2} {H * 40 // 100} {W // 2} {H * 10 // 100} 400"); time.sleep(1.5); foto("wifi_abajo"); cierres("claro")
paso("todo a color"); ajustar(drawer_themed_icons=False); cajon(); barra(); buscar("zorro"); foto("cinco_color"); buscar("zorro alb"); foto("una_color"); cierres("a color")
paso("texto grande"); sh("settings put system font_scale 1.3"); time.sleep(4); inicio(3); cajon(); barra(); buscar("zorro"); foto("letra_grande"); buscar("zorro alb"); foto("letra_grande_una"); sh("settings put system font_scale 1.0"); time.sleep(3); cierres("letra grande")
paso("fondo del cajón entero"); ajustar(pref_drawerOpacity=1.0); cajon(); foto("cajon_entero"); barra(); buscar("zebra"); foto("tres_entero"); cierres("entero")

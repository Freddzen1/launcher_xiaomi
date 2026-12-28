"""Qué se ve con 0, 1, 2, 3, 4 y 5 apps, con pregunta y sin nada escrito, y cómo se mueve."""
ajustar(themed_icons=True, drawer_themed_icons=True)
paso("cajón"); cajon(); foto("cajon"); medidas("cajón"); cierres("cajón")
paso("sin escribir"); barra(); foto("vacio"); medidas("vacío")
for n, q in ((5, "zorro"), (4, "zorro al"), (3, "zebra"), (2, "zorro alt"), (1, "zorro alb"), (1, "zorro ci"), (0, "qxjwk")):
    paso(f"{n} apps: {q}"); buscar(q); foto(f"apps_{n}_{q.split()[-1]}")
    if n in (5, 1): medidas(q)
    cierres(q)
paso("pregunta"); buscar("cuanto mide el chimborazo?"); foto("pregunta"); medidas("pregunta"); cierres("pregunta")
paso("dos palabras, sin pregunta"); buscar("zorro ala"); foto("dos_palabras")
paso("sin teclado"); buscar("zorro", 3); sh(f"input swipe {W // 2} {H * 40 // 100} {W // 2} {H * 36 // 100} 400"); time.sleep(2); foto("sin_teclado"); medidas("sin teclado")
sh(f"input swipe {W // 2} {H * 70 // 100} {W // 2} {H * 30 // 100} 300"); time.sleep(1.5); foto("lista_subida"); cierres("sin teclado")
paso("cajón entero, oscuro"); ajustar(pref_drawerOpacity=1.0); cajon(); barra(); buscar("zorro"); foto("entero"); ajustar(pref_drawerOpacity=0.5); cajon()
paso("moverse"); barra(); buscar("zorro"); tira("mueve_chica", "input text '%sal'"); tira("mueve_una", "input text 'b'"); cierres("moverse")

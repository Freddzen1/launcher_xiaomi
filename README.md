# launcher_xiaomi 🦜

Lawnchair con **modo encima de POCO**: el launcher de POCO/HyperOS se queda
como predeterminado (así los gestos de pantalla completa funcionan) y, cada vez
que aparece su inicio, un servicio de accesibilidad abre Lawnchair encima.

- `overlay/`: los archivos nuevos (servicio, ajustes, textos).
- `patches/`: cambios sobre el código de Lawnchair, como diffs de git (recorte de la
  cámara, grupos del cajón, cuadro multimedia, navegación de Maps, widgets en las barras, Privado,
  «Preguntarle a Luna» en la búsqueda, «De un vistazo» más arriba).
- `apply.py`: aplica `patches/`, copia `overlay/` sobre Lawnchair y registra el servicio en el manifest.
- `.github/workflows/apk.yml`: baja Lawnchair (versión fija), aplica el modo y arma el APK.
- `signing/debug.keystore`: firma de depuración fija (contraseña `android`), solo
  para que cada APK nuevo se instale encima del anterior.

Basado en [Lawnchair](https://github.com/LawnchairLauncher/lawnchair) (GPL-3.0).

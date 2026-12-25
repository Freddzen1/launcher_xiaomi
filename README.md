# launcher_xiaomi 🦜

Lawnchair con **modo encima de POCO**: el launcher de POCO/HyperOS se queda
como predeterminado (así los gestos de pantalla completa funcionan) y, cada vez
que aparece su inicio, un servicio de accesibilidad abre Lawnchair encima.

- `overlay/`: los archivos nuevos (servicio, ajustes, textos).
- `patches/`: cambios sobre el código de Lawnchair, como diffs de git (recorte de la
  cámara, grupos del cajón, cuadro multimedia, navegación de Maps, widgets en las barras, Privado,
  «Preguntarle a Luna» en la búsqueda, «De un vistazo» más arriba).
- `apply.py`: aplica `patches/`, copia `overlay/` sobre Lawnchair y registra el servicio en el manifest.
- `.github/workflows/apk.yml`: baja Lawnchair (versión fija), aplica el modo y arma dos APK: `lawnchair-poco`
  (el de siempre, de prueba) y `lawnchair-poco-final` (el mismo, achicado y más ligero).
  Tienen el mismo paquete y la misma firma, así que uno se instala encima del otro.
- `comprobar_apks.py`: revisa eso mismo y que al final no le falte nada de lo que añade este repo.
- `signing/debug.keystore`: firma de depuración fija (contraseña `android`), solo
  para que cada APK nuevo se instale encima del anterior.

Basado en [Lawnchair](https://github.com/LawnchairLauncher/lawnchair) (GPL-3.0).

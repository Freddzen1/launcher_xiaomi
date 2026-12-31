# launcher_xiaomi 🦜

Lawnchair con **modo encima de POCO**: el launcher de POCO/HyperOS se queda
como predeterminado (así los gestos de pantalla completa funcionan) y, cada vez
que aparece su inicio, un servicio de accesibilidad abre Lawnchair encima.

- `overlay/`: los archivos nuevos (servicio, ajustes, textos).
- `patches/`: cambios sobre el código de Lawnchair, como diffs de git (recorte de la
  cámara, grupos del cajón, cuadro multimedia, navegación de Maps, widgets en las barras, Privado,
  «Preguntarle a Luna» en la búsqueda, «De un vistazo» propio, buscador del cajón, dock más cerca de la
  barra de abajo, inicio y cajón con el celular acostado).
- `apply.py`: aplica `patches/`, copia `overlay/` sobre Lawnchair y registra el servicio en el manifest.
- `.github/workflows/apk.yml`: baja Lawnchair (versión fija), aplica el modo y arma dos APK: `lawnchair-poco`
  (el de siempre, de prueba) y `lawnchair-poco-final` (el mismo, achicado y más ligero).
  Tienen el mismo paquete y la misma firma, así que uno se instala encima del otro.
- `comprobar_apks.py`: revisa eso mismo y que al final no le falte nada de lo que añade este repo.
- `signing/debug.keystore`: firma de depuración fija (contraseña `android`), solo
  para que cada APK nuevo se instale encima del anterior.
- `signing/firmar.sh`: pasa un APK a una llave propia, que se guarda fuera de este repo (secretos `LLAVE_NUEVA`
  y `LLAVE_NUEVA_CLAVE`). Mientras no existan, todo sigue con la firma de siempre. `signing/probar_llave.py` lo
  prueba en un celular emulado con llaves de usar y tirar.

## «De un vistazo» propio

Los parches 27 y 28 ponen uno propio en lugar del de Lawnchair, con dos diseños (Clásico y
Galletas), tarjetas (ruta, linterna, calendario, música, saludo, batería y más) y
contadores de lo que falta abrir. Las ideas son de
[Smartspacer](https://github.com/KieronQuinn/Smartspacer); el código es de aquí.

- Los datitos salen de dos en dos, con el clima de primero, y los demás al deslizar (parche 32). Las
  animaciones son cortas, salen solo cuando algo cambia y respetan las del celular si están apagadas.
- Galletas (parches 33 y 34) va siempre en oscuro: cada datito en su galleta y la música en un disco
  chiquito junto al clima. Tocar el disco pausa o sigue. Gira mientras suena, a 24 cuadros por segundo
  y solo si se ve; en ahorro de batería se queda quieto.
- Arriba de las galletas va una sola línea: el saludo sale media hora desde la primera vez que se mira el
  inicio en la mañana (5:00), la tarde (12:00) y la noche (19:00), y después vuelve la fecha.
- En Galletas, un evento del calendario es una galleta con los minutos que faltan (parche 36). Sale una hora
  antes, se va diez minutos después de empezar y al tocarla crece ahí mismo con el nombre, la hora y el
  lugar. Con música, el disco no se mueve y el clima pasa a la página siguiente. Atrás lo cierra, y desde
  este parche también cierra el cajón, las carpetas y los menús antes de Android 14, donde no hacía nada.
- En Galletas, cada datito tiene su propia forma, igual que en los ajustes (parche 37): el clima un solecito,
  el calendario un cuadrado redondeado, WhatsApp un trébol, Telegram una píldora, y así. La más puntiaguda
  es la de la linterna, que no lleva número.
- La salida y la puesta del sol salen media hora antes de su hora y se van cuatro minutos después, en los
  dos diseños (parche 38). El resto del día no aparecen.
- Se ajusta en Ajustes → De un vistazo. En la última fila se vuelve al de Lawnchair.
- Cada permiso se pide solo al prender lo que lo necesita. Sin él, esa parte no sale y nada más cambia.
- El clima se lee del widget de la app de Google, escondido; en un celular sin esa app no sale. Nada de
  esto se conecta a internet por su cuenta (parche 41).
- En Galletas, los íconos del clima son 16, en pixel art y dibujados aquí (parche 41). Cuál toca sale de las
  palabras con que Google describe su foto, en español o en inglés; si no se entienden, queda la foto de
  Google. El Clásico usa siempre la foto de Google. Los de pixel art se mueven
  diez segundos cada vez que se vuelve a ver el inicio, a 20 cuadros por segundo, y luego descansan; en
  ahorro de batería o sin las animaciones del celular no se mueven.
- La ciudad sirve para saber dónde está el sol, y se elige de una lista que viene en el launcher: todas las de
  Ecuador y las grandes del mundo. Los datos son de [GeoNames](https://www.geonames.org) (CC BY 4.0).
- De los mensajes se lee solo cuántos hay.

## Buscador del cajón

El parche 29 rediseña el buscador: el cajón llega hasta el borde de arriba, todo va en un solo
tono sacado del fondo de pantalla y solo resalta lo que abre Enter.

El parche 35 lo pasa a oscuro cuando el celular está en tema oscuro: el desenfoque se queda, pero
debajo de un velo casi negro del color del tema, y lo que abre Enter va en el acento oscuro. Con un
fondo de pantalla claro, o donde no hay desenfoque, el velo tapa más.

El parche 39 lo lleva a casi negro, también con un color de tema muy vivo: el velo, la barra, las
pestañas, las tarjetas y la placa de los íconos temáticos quedan con apenas el tinte del tema. Esa
placa es una sola para todo el launcher, así que los íconos del inicio también cambian.

El parche 40 funde en un degradado los colores de la G, el micrófono y Lens, con los mismos tonos del
tema, y sube la G al alto del micrófono en la barra del inicio, el cajón y la búsqueda. Además, la
barra del inicio cambia de color junto con el tema, y en pantallas angostas el texto de la barra vacía
termina en puntos antes del micrófono.

- Las apps van en tarjetas: la primera grande y las demás alrededor. Si es una sola, trae sus accesos directos.
- El ícono se adapta a su tarjeta: si es temático se usa solo el dibujo; si no, va a todo color en forma de galleta.
- «Buscar en la web», «Buscar más apps» y los ajustes se quedan abajo y suben con el teclado.

## Con el celular acostado

El parche 42 acomoda el inicio y el cajón para cuando el celular está de lado. De pie y en tabletas todo
sigue igual.

- El dock va abajo, en una sola fila con la barra a la derecha. Para pasarla a la izquierda se cambia
  `LANDSCAPE_BAR_AT_END` en `DeviceProfile.java`.
- Los íconos del inicio se achican hasta caber enteros en su fila. Si con sus nombres no caben, los nombres
  se esconden mientras esté acostado.
- El cajón tiene el doble de columnas, con la barra y las filas más bajas, y en Trabajo el botón de pausar
  queda solo con su ícono.
- La música y Maps van en una fila más baja, y la píldora de Maps se acuesta.

## Música y Maps en el cajón

Comparten una sola fila (`NowRow`, parche 43). Solas ocupan todo el ancho. A la vez, Maps queda a la derecha
en una píldora que se llena como una marea mientras avanza el viaje. Tocar la píldora la hace crecer, con el
camino y «Salir», y la música pasa a ser la píldora, con la pausa y siguiente. `MediaParts` y `NavParts` dicen
dónde va cada parte en cada tamaño.

Basado en [Lawnchair](https://github.com/LawnchairLauncher/lawnchair) (GPL-3.0).

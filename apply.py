#!/usr/bin/env python3
"""Aplica el «modo encima de POCO» sobre una copia de Lawnchair.

Uso: python3 apply.py <carpeta de lawnchair>
Copia los archivos de overlay/ y registra el servicio y la pantalla de
ajustes en lawnchair/AndroidManifest.xml. Además deja que una app propia
sea el canal de contenido aunque el sistema la esconda de la búsqueda de
servicios (ver patch_feed).
"""
import os
import shutil
import subprocess
import sys

root = sys.argv[1]
here = os.path.dirname(os.path.abspath(__file__))
overlay = os.path.join(here, "overlay")

# ── Parches de patches/ (en orden por nombre) ────────────────────────────
# Cambios hechos directo sobre Lawnchair (versión fija del workflow), como
# diffs de git. Van primero, sobre el código sin tocar.
patches = os.path.join(here, "patches")
if os.path.isdir(patches):
    for name in sorted(os.listdir(patches)):
        if name.endswith(".patch"):
            subprocess.run(
                ["git", "apply", "--whitespace=nowarn", os.path.join(patches, name)],
                cwd=root,
                check=True,
            )
            print("parche:", name)

for base, _, files in os.walk(overlay):
    for name in files:
        src = os.path.join(base, name)
        dst = os.path.join(root, os.path.relpath(src, overlay))
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.copyfile(src, dst)
        print("copiado:", os.path.relpath(dst, root))

manifest = os.path.join(root, "lawnchair", "AndroidManifest.xml")
text = open(manifest, encoding="utf-8").read()
if "PocoOverlayService" not in text:
    anchor = "    </application>"
    assert anchor in text, "no encontré </application> en el manifest de Lawnchair"
    block = """
        <!-- Modo encima de POCO (launcher_xiaomi) -->
        <service
            android:name="app.lawnchair.poco.PocoOverlayService"
            android:exported="false"
            android:label="@string/poco_overlay_label"
            android:permission="android.permission.BIND_ACCESSIBILITY_SERVICE">
            <intent-filter>
                <action android:name="android.accessibilityservice.AccessibilityService" />
            </intent-filter>
            <meta-data
                android:name="android.accessibilityservice"
                android:resource="@xml/poco_overlay_service" />
        </service>
        <activity
            android:name="app.lawnchair.poco.PocoSettingsActivity"
            android:exported="true"
            android:label="@string/poco_overlay_title"
            android:theme="@android:style/Theme.DeviceDefault" />
"""
    text = text.replace(anchor, block + anchor, 1)
    open(manifest, "w", encoding="utf-8").write(text)
    print("manifest: servicio y ajustes registrados")


# ── Canal de contenido propio ────────────────────────────────────────────
# Lawnchair lista y valida los proveedores preguntándole a Android por el
# intent WINDOW_OVERLAY. Algunas capas (HyperOS) esconden a veces el
# servicio de una app en esas búsquedas aunque esté instalado. Para la app
# de abajo: se la agrega a la lista y se la valida por su nombre, se confía
# en su firma y se conecta al servicio directo, sin depender de la búsqueda.
FEED_PACKAGE = "com.freddzen.luna"
FEED_SERVICE = "com.pocketpal.LunaFeedService"


def patch(path, pairs):
    full = os.path.join(root, path)
    text = open(full, encoding="utf-8").read()
    if FEED_PACKAGE in text:
        return
    for old, new in pairs:
        assert old in text, f"no encontré en {path}:\n{old}"
        text = text.replace(old, new, 1)
    open(full, "w", encoding="utf-8").write(text)
    print("parcheado:", path)


patch(
    "lawnchair/src/app/lawnchair/FeedBridge.kt",
    [
        (
            # Validarla aunque resolveService no la encuentre.
            "            return info != null && isSigned()\n",
            "            return (info != null || isExtraFeed(context, packageName)) && isSigned()\n",
        ),
        (
            # Confiar en su firma (como neofeed).
            '            whitelist["com.saulhdev.neofeed"] = getSignatureHash(context, "com.saulhdev.neofeed")\n',
            '            whitelist["com.saulhdev.neofeed"] = getSignatureHash(context, "com.saulhdev.neofeed")\n'
            f'            whitelist["{FEED_PACKAGE}"] = getSignatureHash(context, "{FEED_PACKAGE}")\n',
        ),
        (
            # Agregarla a la lista si está instalada.
            "            .map { it.serviceInfo.applicationInfo }\n            .distinct()\n",
            "            .map { it.serviceInfo.applicationInfo }\n"
            "            .plus(listOfNotNull(extraFeedInfo(context)))\n"
            "            .distinctBy { it.packageName }\n",
        ),
        (
            "        private val whitelist = mutableMapOf<String, Long?>()\n",
            "        private val whitelist = mutableMapOf<String, Long?>()\n\n"
            f'        const val EXTRA_FEED_PACKAGE = "{FEED_PACKAGE}"\n'
            f'        const val EXTRA_FEED_SERVICE = "{FEED_SERVICE}"\n\n'
            "        /** El servicio del canal propio, si la app está instalada. */\n"
            "        fun isExtraFeed(context: Context, packageName: String): Boolean =\n"
            "            packageName == EXTRA_FEED_PACKAGE && runCatching {\n"
            "                context.packageManager.getServiceInfo(\n"
            "                    android.content.ComponentName(EXTRA_FEED_PACKAGE, EXTRA_FEED_SERVICE), 0,\n"
            "                )\n"
            "            }.isSuccess\n\n"
            "        private fun extraFeedInfo(context: Context) =\n"
            "            if (isExtraFeed(context, EXTRA_FEED_PACKAGE)) {\n"
            "                runCatching { context.packageManager.getApplicationInfo(EXTRA_FEED_PACKAGE, 0) }.getOrNull()\n"
            "            } else {\n"
            "                null\n"
            "            }\n",
        ),
    ],
)

patch(
    "lawnchair/src/com/google/android/libraries/launcherclient/LauncherClient.java",
    [
        (
            # Conectarse al servicio por su nombre (sin búsqueda).
            "    static Intent getIntent(Context context, boolean proxy) {\n"
            "        BridgeInfo bridgeInfo = proxy ? FeedBridge.Companion.getInstance(context).resolveBridge() : null;\n"
            "        String pkg = context.getPackageName();\n"
            "        return new Intent(\"com.android.launcher3.WINDOW_OVERLAY\")\n",
            "    static Intent getIntent(Context context, boolean proxy) {\n"
            "        Intent intent = getIntentInner(context, proxy);\n"
            f'        if ("{FEED_PACKAGE}".equals(intent.getPackage())) {{\n'
            f'            intent.setClassName("{FEED_PACKAGE}", "{FEED_SERVICE}");\n'
            "        }\n"
            "        return intent;\n"
            "    }\n\n"
            "    private static Intent getIntentInner(Context context, boolean proxy) {\n"
            "        BridgeInfo bridgeInfo = proxy ? FeedBridge.Companion.getInstance(context).resolveBridge() : null;\n"
            "        String pkg = context.getPackageName();\n"
            "        return new Intent(\"com.android.launcher3.WINDOW_OVERLAY\")\n",
        ),
    ],
)

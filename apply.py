#!/usr/bin/env python3
"""Aplica el «modo encima de POCO» sobre una copia de Lawnchair.

Uso: python3 apply.py <carpeta de lawnchair>
Copia los archivos de overlay/ y registra el servicio y la pantalla de
ajustes en lawnchair/AndroidManifest.xml.
"""
import os
import shutil
import sys

root = sys.argv[1]
here = os.path.dirname(os.path.abspath(__file__))
overlay = os.path.join(here, "overlay")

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

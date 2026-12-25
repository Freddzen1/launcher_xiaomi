#!/usr/bin/env python3
"""Comprueba que la versión final se pueda instalar encima de la de siempre.

Uso: python3 comprobar_apks.py <apk de siempre> <apk final>
Falla si cambian el nombre de paquete, el número de versión o la firma, o si al
achicar el código se perdió algo de lo que añade este repo (clases, textos o
partes registradas en el manifest).
"""
import glob
import os
import re
import struct
import subprocess
import sys
import zipfile

NUESTRO = ("Lapp/lawnchair/nova/", "Lapp/lawnchair/poco/")
TEXTOS = ("string/category_", "string/nova_", "string/poco_overlay_")
# Herramientas que Lawnchair pone solo en la versión de prueba: LeakCanary y las vistas
# previas de Android Studio (debugImplementation de su build.gradle). La app no las usa.
DE_PRUEBA = (
    "leakcanary.",
    "com.android.tools.studio.leakcanary.",
    "androidx.compose.ui.tooling.PreviewActivity",
    "androidx.activity.ComponentActivity",
)
siempre, final = sys.argv[1:3]
tools = max(
    glob.glob(os.path.join(os.environ["ANDROID_HOME"], "build-tools", "*")),
    key=lambda p: [int(n) for n in re.findall(r"\d+", os.path.basename(p))],
)
fallos = []


def run(tool, *args):
    return subprocess.run([os.path.join(tools, tool), *args], check=True, capture_output=True, text=True).stdout


def ficha(apk):
    badging = run("aapt2", "dump", "badging", apk)
    package = re.search(r"package: name='([^']+)' versionCode='(\d+)' versionName='([^']*)'", badging)
    certs = re.findall(r"certificate SHA-256 digest: (\w+)", run("apksigner", "verify", "--print-certs", apk))
    return {
        "paquete": package[1],
        "número de versión": package[2],
        "firma": sorted(set(certs)),
    }, "application-debuggable" in badging


def clases(apk):
    """Los nombres de las clases de este repo que hay en los .dex."""
    found = set()
    with zipfile.ZipFile(apk) as z:
        for name in z.namelist():
            if not re.fullmatch(r"classes\d*\.dex", name):
                continue
            dex = z.read(name)
            string_ids, = struct.unpack_from("<I", dex, 0x3C)
            type_ids, = struct.unpack_from("<I", dex, 0x44)
            count, defs = struct.unpack_from("<II", dex, 0x60)
            for i in range(count):
                kind, = struct.unpack_from("<I", dex, defs + 32 * i)
                text, = struct.unpack_from("<I", dex, type_ids + 4 * kind)
                at, = struct.unpack_from("<I", dex, string_ids + 4 * text)
                while dex[at] & 0x80:
                    at += 1
                at += 1
                found.add(dex[at:dex.index(b"\0", at)].decode("utf-8", "replace"))
    # Las que inventa el compilador para las lambdas no se comparan: R8 las junta.
    return {c for c in found if c.startswith(NUESTRO) and "$$" not in c}


def textos(apk):
    """Cuántas traducciones con contenido tiene cada texto de este repo."""
    found, name = {}, None
    for line in run("aapt2", "dump", "resources", apk).splitlines():
        entry = re.search(r"resource 0x\w+ (\S+)", line)
        if entry:
            name = entry[1] if entry[1].startswith(TEXTOS) else None
        elif name and re.search(r'\) "[^"]', line):
            found[name] = found.get(name, 0) + 1
    return found


def componentes(apk):
    tree = run("aapt2", "dump", "xmltree", "--file", "AndroidManifest.xml", apk)
    pattern = r"E: (activity|activity-alias|service|receiver|provider) .*?:name\(0x\w+\)=\"([^\"]+)\""
    return {m[1] for m in re.findall(pattern, tree, re.S)}


a, a_debug = ficha(siempre)
b, b_debug = ficha(final)
for key in a:
    print(f"{key}: siempre={a[key]} final={b[key]}")
    if a[key] != b[key] or not a[key]:
        fallos.append(f"{key} distinto: la final no se podría instalar encima")
print(f"de prueba: siempre={a_debug} final={b_debug}")
if b_debug:
    fallos.append("la final sigue siendo de prueba")

for what, read in (("clases", clases), ("textos", textos), ("partes del manifest", componentes)):
    old, new = read(siempre), read(final)
    lost = sorted(set(old) - set(new))
    print(f"{what}: siempre={len(old)} final={len(new)} faltan={lost}")
    if not old:
        fallos.append(f"no se pudieron leer: {what}")
    fallos += [f"falta en la final: {x}" for x in lost if not x.startswith(DE_PRUEBA)]

with zipfile.ZipFile(final) as z:
    print("perfil de arranque:", "assets/dexopt/baseline.prof" in z.namelist())
for apk in (siempre, final):
    print(f"{os.path.basename(apk)}: {os.path.getsize(apk) / 1e6:.1f} MB")

for f in fallos:
    print(f"::error::{f}")
if fallos:
    sys.exit(1)
print(f"::notice::Mismo paquete ({a['paquete']}), versión ({a['número de versión']}) y firma ({a['firma'][0][:16]}…)")

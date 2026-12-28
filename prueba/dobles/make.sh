#!/bin/bash
# Arma las apps de mentira. Uso: make.sh <carpeta de salida>
set -e
cd "$(dirname "$0")"; OUT=$1; mkdir -p $OUT; W=$(mktemp -d)
BT=$(ls -d $ANDROID_HOME/build-tools/* | sort -V | tail -1); JAR=$(ls -d $ANDROID_HOME/platforms/android-*/android.jar | sort -V | tail -1)
javac -nowarn --release 11 -cp $JAR -d $W/c $(find src -name '*.java') 2>&1 | grep -v "^Note" || true
$BT/d8 --min-api 26 --lib $JAR --output $W $(find $W/c -name '*.class')
$BT/aapt2 compile --dir res -o $W/res.zip
app() { # paquete, nombre, ícono, dentro de la pantalla, otras partes
  cat > $W/M.xml <<X
<manifest xmlns:android="http://schemas.android.com/apk/res/android" package="$1" android:versionCode="1" android:versionName="1">
<uses-sdk android:minSdkVersion="26" android:targetSdkVersion="34"/>
<application android:label="$2" android:icon="$3" android:theme="@android:style/Theme.DeviceDefault">
<activity android:name="prueba.Pantalla" android:exported="true"><intent-filter><action android:name="android.intent.action.MAIN"/><category android:name="android.intent.category.LAUNCHER"/></intent-filter>$4</activity>
$5</application>$6</manifest>
X
  $BT/aapt2 link -I $JAR --manifest $W/M.xml -o $W/a.apk $W/res.zip
  (cd $W && zip -q a.apk classes.dex) ; $BT/zipalign -f 4 $W/a.apk $W/b.apk
  $BT/apksigner sign --ks ~/.android/debug.keystore --ks-pass pass:android --out $OUT/$1.apk $W/b.apk; rm -f $W/a.apk $W/b.apk
}
app prueba.ala "Zorro ala" @mipmap/i_azul
app prueba.alba "Zorro alba" @mipmap/i_blanco '<meta-data android:name="android.app.shortcuts" android:resource="@xml/atajos"/>'
app prueba.alto "Zorro alto" @mipmap/i_verde
app prueba.alta "Zorro alta con un nombre muy largo" @mipmap/i_foto
app prueba.cinco "Zorro cinco" @drawable/viejo
app prueba.mar "Zebra mar" @mipmap/i_blanco
app prueba.mes "Zebra mes" @drawable/viejo
app prueba.mil "Zebra mil" @mipmap/i_azul
app prueba.tienda "Tienda" @mipmap/i_verde '<intent-filter><action android:name="android.intent.action.VIEW"/><category android:name="android.intent.category.DEFAULT"/><category android:name="android.intent.category.BROWSABLE"/><data android:scheme="market"/></intent-filter><intent-filter><action android:name="app.lawnchair.icons.THEMED_ICON"/><category android:name="android.intent.category.DEFAULT"/></intent-filter>'
app com.freddzen.luna "Luna" @mipmap/i_foto "" '<activity android:name="com.pocketpal.AssistActivity" android:exported="true"><intent-filter><action android:name="com.freddzen.luna.action.ASK"/><category android:name="android.intent.category.DEFAULT"/></intent-filter></activity>'
app prueba.fondo "Fondo" @mipmap/i_verde "" '<activity android:name="prueba.Fondo" android:exported="true"/>' '<uses-permission android:name="android.permission.SET_WALLPAPER"/>'
app com.google.ar.lens "Lens" @mipmap/i_verde "" '<activity android:name="com.google.vr.apps.ornament.app.lens.LensLauncherActivity" android:exported="true"><intent-filter><action android:name="android.intent.action.MAIN"/><category android:name="android.intent.category.INFO"/></intent-filter></activity>'
# Un Google de mentira, para el celular que no lo trae.
mkdir -p $OUT/sin_google; D=$OUT; OUT=$OUT/sin_google
app com.google.android.googlequicksearchbox "Google" @mipmap/i_blanco '<intent-filter><action android:name="android.search.action.GLOBAL_SEARCH"/><action android:name="android.intent.action.VOICE_COMMAND"/><category android:name="android.intent.category.DEFAULT"/></intent-filter>'
OUT=$D
rm -f $OUT/*.idsig $OUT/*/*.idsig; ls -la $OUT

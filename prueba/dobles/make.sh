#!/bin/bash
# Arma las apps de mentira para la prueba. Uso: make.sh <carpeta de salida>
set -e
cd "$(dirname "$0")"; OUT=$1; mkdir -p $OUT; W=$(mktemp -d)
BT=$(ls -d $ANDROID_HOME/build-tools/* | sort -V | tail -1); JAR=$(ls -d $ANDROID_HOME/platforms/android-*/android.jar | sort -V | tail -1)
javac -nowarn --release 11 -cp $JAR -d $W/c $(find src -name '*.java') 2>&1 | grep -v "^Note" || true
$BT/d8 --min-api 26 --lib $JAR --output $W $(find $W/c -name '*.class')
$BT/aapt2 compile --dir res -o $W/res.zip
app() { # paquete, nombre, xml extra
  cat > $W/M.xml <<X
<manifest xmlns:android="http://schemas.android.com/apk/res/android" package="$1" android:versionCode="1" android:versionName="1">
<uses-sdk android:minSdkVersion="26" android:targetSdkVersion="33"/><uses-permission android:name="android.permission.POST_NOTIFICATIONS"/><uses-permission android:name="android.permission.SET_WALLPAPER"/>$4
<application android:label="$2" android:icon="@drawable/aviso" android:hasCode="true">
<receiver android:name="prueba.Orden" android:exported="true"/>
<activity android:name="prueba.Pantalla" android:exported="true"><intent-filter><action android:name="android.intent.action.MAIN"/><category android:name="android.intent.category.LAUNCHER"/></intent-filter></activity>
$3</application></manifest>
X
  $BT/aapt2 link -I $JAR --manifest $W/M.xml -o $W/a.apk $W/res.zip
  (cd $W && zip -q a.apk classes.dex) ; $BT/zipalign -f 4 $W/a.apk $W/b.apk
  $BT/apksigner sign --ks ~/.android/debug.keystore --ks-pass pass:android --out $OUT/$1.apk $W/b.apk; rm -f $W/a.apk $W/b.apk
}
widget() { echo "<receiver android:name=\"$1\" android:exported=\"true\"><intent-filter><action android:name=\"android.appwidget.action.APPWIDGET_UPDATE\"/></intent-filter><meta-data android:name=\"android.appwidget.provider\" android:resource=\"@xml/widget\"/></receiver>"; }
app com.whatsapp WhatsApp "$(widget com.whatsapp.appwidget.WidgetProvider)"
app com.microsoft.office.outlook Outlook "$(widget com.acompli.acompli.InboxWidgetProvider)"
app org.telegram.messenger Telegram "$(widget org.telegram.messenger.ChatsWidgetProvider)<service android:name=\"prueba.Filas\" android:exported=\"true\" android:permission=\"android.permission.BIND_REMOTEVIEWS\"/>"
app com.google.android.apps.maps Maps "$(widget com.google.android.apps.gmm.widget.traffic.TrafficWidgetProvider)"
app com.google.android.gm Gmail "<provider android:name=\"prueba.Correo\" android:authorities=\"com.google.android.gm\" android:exported=\"true\" android:readPermission=\"com.google.android.gm.permission.READ_CONTENT_PROVIDER\"/>" "<permission android:name=\"com.google.android.gm.permission.READ_CONTENT_PROVIDER\" android:protectionLevel=\"dangerous\"/>"
app com.twitter.android X ""
app com.google.android.googlequicksearchbox Google "$(widget com.google.android.apps.gsa.staticplugins.smartspace.widget.SmartspaceWidgetProvider)<service android:name=\"prueba.Filas\" android:exported=\"true\" android:permission=\"android.permission.BIND_REMOTEVIEWS\"/>"
app prueba.musica Canciones ""
app prueba.mirador Mirador "<activity android:name=\"prueba.Mirador\" android:exported=\"true\"/>" "<queries><package android:name=\"com.google.android.googlequicksearchbox\"/></queries>"
rm -f $OUT/*.idsig; ls -la $OUT

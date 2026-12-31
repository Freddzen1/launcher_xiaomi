package prueba;

import android.app.NotificationChannel;
import android.app.NotificationManager;
import android.content.Context;
import android.content.Intent;

/** Pone avisos como Maps. Corre con app_process y el usuario de Maps: Ruta q=ruta t=... p=46 */
public class Ruta {
    public static void main(String[] a) throws Exception {
        android.os.Looper.prepareMainLooper();
        Class<?> t = Class.forName("android.app.ActivityThread");
        Context s = (Context) t.getMethod("getSystemContext").invoke(t.getMethod("systemMain").invoke(null));
        Context c = s.createPackageContext("com.google.android.apps.maps", 0);
        NotificationManager nm = c.getSystemService(NotificationManager.class);
        nm.createNotificationChannel(new NotificationChannel("c", "Prueba", NotificationManager.IMPORTANCE_LOW));
        Intent in = new Intent();
        for (String x : a) {
            String k = x.substring(0, x.indexOf('=')), v = x.substring(x.indexOf('=') + 1);
            if (v.matches("-?\\d{1,6}")) in.putExtra(k, Integer.parseInt(v)); else in.putExtra(k, v);
        }
        Orden.hacer(c, nm, in);
        System.out.println("aviso puesto como " + c.getPackageName() + ": " + nm.getActiveNotifications().length);
        System.exit(0);
    }
}

package prueba;

import android.appwidget.*;
import android.content.*;
import android.graphics.*;
import android.widget.RemoteViews;

/** Un widget con las mismas partes que el de la app que imita. */
public class Widget extends AppWidgetProvider {
    static int grados = 21;
    static String dice = "Soleado";

    static int r(Context c, String type, String name) { return c.getResources().getIdentifier(name, type, c.getPackageName()); }

    static RemoteViews google(Context c, boolean cards) {
        RemoteViews v = new RemoteViews(c.getPackageName(), r(c, "layout", cards ? "google" : "google_chico"));
        Bitmap b = Bitmap.createBitmap(96, 96, Bitmap.Config.ARGB_8888);
        Canvas k = new Canvas(b); Paint p = new Paint(1);
        p.setColor(0xFFFDD835); k.drawCircle(58, 38, 30, p);
        if (grados != 21) { k.drawColor(0, PorterDuff.Mode.CLEAR); p.setColor(0xFF1565E0); k.drawCircle(48, 86, 9, p); }
        p.setColor(0xFFF1F1F1); k.drawCircle(34, 58, 22, p); k.drawCircle(60, 64, 18, p);
        v.setImageViewBitmap(r(c, "id", "cielo"), b);
        v.setContentDescription(r(c, "id", "cielo"), dice);
        v.setTextViewText(r(c, "id", "grados"), grados + " °C");
        android.app.PendingIntent open = android.app.PendingIntent.getActivity(c, 0, new Intent(c, Pantalla.class), 67108864);
        v.setOnClickPendingIntent(r(c, "id", "clima"), open);
        if (cards) {
            v.setRemoteAdapter(r(c, "id", "tarjetas"), new Intent(c, Filas.class));
            v.setPendingIntentTemplate(r(c, "id", "tarjetas"), android.app.PendingIntent.getActivity(c, 1, new Intent(c, Pantalla.class),
                    android.os.Build.VERSION.SDK_INT >= 31 ? 33554432 : 0));
        }
        return v;
    }

    @Override
    public void onUpdate(Context c, AppWidgetManager m, int[] ids) {
        for (int id : ids) {
            RemoteViews v;
            if (c.getPackageName().contains("telegram")) {
                v = new RemoteViews(c.getPackageName(), r(c, "layout", "lista"));
                v.setRemoteAdapter(r(c, "id", "list_view"), new Intent(c, Filas.class));
            } else if (c.getPackageName().endsWith("maps")) {
                v = new RemoteViews(c.getPackageName(), r(c, "layout", "mapa"));
                Bitmap b = Bitmap.createBitmap(300, 170, Bitmap.Config.ARGB_8888);
                Canvas k = new Canvas(b); Paint p = new Paint(); k.drawColor(0xFFE8EAED);
                p.setColor(0xFF63D668); k.drawRect(0, 40, 300, 48, p);
                p.setColor(0xFFF23C32); k.drawRect(0, 100, 90, 108, p);
                v.setImageViewBitmap(r(c, "id", "traffic_widget_map_image_1"), b);
            } else if (c.getPackageName().endsWith("googlequicksearchbox")) {
                v = google(c, true);
                // Como el de verdad: si se pide chico, no trae las tarjetas.
                if (android.os.Build.VERSION.SDK_INT >= 31) {
                    java.util.Map<android.util.SizeF, RemoteViews> all = new java.util.HashMap<>();
                    all.put(new android.util.SizeF(60, 40), google(c, false));
                    all.put(new android.util.SizeF(250, 60), v);
                    v = new RemoteViews(all);
                }
            } else {
                v = new RemoteViews(c.getPackageName(), r(c, "layout", "numero"));
                v.setTextViewText(r(c, "id", "subtitle"), "3 mensajes no leídos de 2 chats");
                v.setTextViewText(r(c, "id", "inbox_unread_counter"), "12");
            }
            m.updateAppWidget(id, v);
        }
    }
}

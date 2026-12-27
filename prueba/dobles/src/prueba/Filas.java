package prueba;

import android.content.Intent;
import android.view.View;
import android.widget.RemoteViews;
import android.widget.RemoteViewsService;

/** Tres chats: uno con 4, uno silenciado con 7 y uno ya leído con 2. Suman 4. */
public class Filas extends RemoteViewsService {
    @Override
    public RemoteViewsFactory onGetViewFactory(Intent i) {
        return new RemoteViewsFactory() {
            public void onCreate() {}
            public void onDataSetChanged() {}
            public void onDestroy() {}
            public int getCount() { return getPackageName().contains("telegram") ? 3 : 2; }
            public RemoteViews getViewAt(int n) {
                if (!getPackageName().contains("telegram")) {
                    RemoteViews g = new RemoteViews(getPackageName(), Widget.r(Filas.this, "layout", "google_fila"));
                    g.setTextViewText(Widget.r(Filas.this, "id", "titulo"), n == 0 ? "Hora de salir para tomar un café" : "Paquete en camino");
                    g.setTextViewText(Widget.r(Filas.this, "id", "detalle"), n == 0 ? "4:00 p.m. - 5:00 p.m." : "Llega mañana");
                    android.graphics.Bitmap b = android.graphics.Bitmap.createBitmap(72, 72, android.graphics.Bitmap.Config.ARGB_8888);
                    android.graphics.Paint p = new android.graphics.Paint(1);
                    p.setColor(-1);
                    new android.graphics.Canvas(b).drawRoundRect(12, 14, 60, 62, 8, 8, p);
                    g.setImageViewBitmap(Widget.r(Filas.this, "id", "icono"), b);
                    g.setImageViewBitmap(Widget.r(Filas.this, "id", "fondo"), android.graphics.Bitmap.createBitmap(8, 8, android.graphics.Bitmap.Config.ARGB_8888));
                    g.setOnClickFillInIntent(Widget.r(Filas.this, "id", "fila"), new Intent().putExtra("n", n));
                    return g;
                }
                RemoteViews v = new RemoteViews(getPackageName(), Widget.r(Filas.this, "layout", "fila"));
                int b = Widget.r(Filas.this, "id", "shortcut_widget_item_badge");
                v.setTextViewText(b, n == 0 ? "4" : n == 1 ? "7" : "2");
                v.setBoolean(b, "setEnabled", n != 1);
                v.setViewVisibility(b, n == 2 ? View.GONE : View.VISIBLE);
                return v;
            }
            public RemoteViews getLoadingView() { return null; }
            public int getViewTypeCount() { return 1; }
            public long getItemId(int n) { return n; }
            public boolean hasStableIds() { return true; }
        };
    }
}

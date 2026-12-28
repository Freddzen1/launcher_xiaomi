package prueba;
import android.app.PendingIntent; import android.appwidget.*; import android.content.*; import android.widget.RemoteViews;
/** Una pastilla de 66 dp centrada, con las medidas del buscador de Luna. */
public class Barra extends AppWidgetProvider {
    @Override public void onUpdate(Context c, AppWidgetManager m, int[] ids) {
        RemoteViews v = new RemoteViews(c.getPackageName(), c.getResources().getIdentifier("barra", "layout", c.getPackageName()));
        v.setOnClickPendingIntent(android.R.id.text1, PendingIntent.getActivity(c, 1,
            new Intent().setClassName(c.getPackageName(), "prueba.Pantalla").putExtra("desde", "widget").addFlags(Intent.FLAG_ACTIVITY_NEW_TASK), PendingIntent.FLAG_IMMUTABLE));
        m.updateAppWidget(ids, v);
    }
}

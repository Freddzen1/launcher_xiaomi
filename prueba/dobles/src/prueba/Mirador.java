package prueba;

import android.app.Activity;
import android.appwidget.*;
import android.content.*;
import android.content.res.Resources;
import android.graphics.*;
import android.graphics.drawable.Drawable;
import android.os.*;
import android.util.Log;
import android.view.*;
import android.widget.*;
import java.io.*;

/** Muestra el widget «De un vistazo» de Google y escribe en el registro todo lo que trae cada parte. */
public class Mirador extends Activity {
    static final String APP = "com.google.android.googlequicksearchbox";
    static final String CLASE = "com.google.android.apps.gsa.staticplugins.smartspace.widget.SmartspaceWidgetProvider";
    AppWidgetHostView vista; String nombre = "x"; int fotos;

    @Override protected void onCreate(Bundle b) {
        super.onCreate(b);
        nombre = getIntent().getStringExtra("q");
        AppWidgetManager m = AppWidgetManager.getInstance(this);
        for (AppWidgetProviderInfo p : m.getInstalledProviders()) if (p.provider.getPackageName().contains("google")) Log.i("mirador", "hay " + p.provider.flattenToShortString());
        AppWidgetHost h = new AppWidgetHost(getApplicationContext(), 77);
        h.deleteHost(); h = new AppWidgetHost(getApplicationContext(), 77);
        int id = h.allocateAppWidgetId();
        float d = getResources().getDisplayMetrics().density; int w = getResources().getConfiguration().screenWidthDp, a = getResources().getConfiguration().screenHeightDp / 4;
        Bundle o = new Bundle();
        o.putInt(AppWidgetManager.OPTION_APPWIDGET_MIN_WIDTH, w); o.putInt(AppWidgetManager.OPTION_APPWIDGET_MAX_WIDTH, w);
        o.putInt(AppWidgetManager.OPTION_APPWIDGET_MIN_HEIGHT, a); o.putInt(AppWidgetManager.OPTION_APPWIDGET_MAX_HEIGHT, a);
        ComponentName c = new ComponentName(APP, CLASE);
        boolean ok = m.bindAppWidgetIdIfAllowed(id, c, o);
        Log.i("mirador", nombre + " puesto " + ok);
        if (!ok) return;
        vista = h.createView(getApplicationContext(), id, m.getAppWidgetInfo(id));
        FrameLayout f = new FrameLayout(this); f.setBackgroundColor(0xFF24305E);
        f.addView(vista, new FrameLayout.LayoutParams((int) (w * d), (int) (a * d), Gravity.CENTER)); setContentView(f);
        h.startListening();
        for (int s : new int[] {6, 14, 24}) new Handler(Looper.getMainLooper()).postDelayed(() -> { Log.i("mirador", nombre + " mirada " + s); fotos = 0; mira(vista, 0, s); Log.i("mirador", nombre + " listo " + s); }, s * 1000L);
    }

    void mira(View v, int n, int s) {
        String id = "-";
        try { id = createPackageContext(APP, 0).getResources().getResourceEntryName(v.getId()); } catch (Exception | Error e) { }
        StringBuilder t = new StringBuilder("ARBOL " + nombre + " " + s + " " + n + " " + v.getClass().getSimpleName() + " id=" + id + " ve=" + (v.getVisibility() == View.VISIBLE) + " " + v.getWidth() + "x" + v.getHeight());
        if (v.getContentDescription() != null) t.append(" dice=«").append(v.getContentDescription()).append("»");
        if (Build.VERSION.SDK_INT >= 30 && v.getStateDescription() != null) t.append(" estado=«").append(v.getStateDescription()).append("»");
        if (v.getTooltipText() != null) t.append(" globo=«").append(v.getTooltipText()).append("»");
        if (v.getTag() != null) t.append(" marca=").append(v.getTag());
        if (v instanceof TextView) t.append(" texto=«").append(((TextView) v).getText()).append("»");
        if (v instanceof ImageView && ((ImageView) v).getDrawable() != null) {
            Drawable k = ((ImageView) v).getDrawable(); t.append(" dibujo=").append(k.getClass().getSimpleName()).append(" ").append(k.getIntrinsicWidth()).append("x").append(k.getIntrinsicHeight());
            try {
                int w = Math.max(1, Math.min(192, k.getIntrinsicWidth())), a = Math.max(1, Math.min(192, k.getIntrinsicHeight()));
                Bitmap m = Bitmap.createBitmap(w, a, Bitmap.Config.ARGB_8888); Rect r = k.copyBounds(); k.setBounds(0, 0, w, a); k.draw(new Canvas(m)); k.setBounds(r);
                try (OutputStream f = new FileOutputStream(new File(getFilesDir(), nombre + "_" + s + "_" + (fotos++) + ".png"))) { m.compress(Bitmap.CompressFormat.PNG, 100, f); }
            } catch (Exception e) { t.append(" sin foto ").append(e); }
        }
        Log.i("mirador", t.toString());
        if (v instanceof ViewGroup) for (int i = 0; i < ((ViewGroup) v).getChildCount(); i++) mira(((ViewGroup) v).getChildAt(i), n + 1, s);
    }
}

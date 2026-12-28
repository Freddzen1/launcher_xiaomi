package prueba;

import android.app.*;
import android.content.*;
import android.graphics.*;
import android.graphics.drawable.Icon;
import android.media.MediaMetadata;
import android.media.session.*;
import android.os.*;

/** Hace de otra app: pone avisos, música o una ruta cuando se lo piden por adb. */
public class Orden extends BroadcastReceiver {
    static MediaSession session;

    @Override
    public void onReceive(Context c, Intent in) {
        NotificationManager nm = c.getSystemService(NotificationManager.class);
        nm.createNotificationChannel(new NotificationChannel("c", "Prueba", NotificationManager.IMPORTANCE_LOW));
        String q = String.valueOf(in.getStringExtra("q"));
        int icon = c.getResources().getIdentifier("aviso", "drawable", c.getPackageName());
        Notification.Builder b = new Notification.Builder(c, "c").setSmallIcon(icon);
        switch (q) {
            case "avisos":
                nm.cancelAll();
                for (int i = 0; i < in.getIntExtra("n", 1); i++)
                    nm.notify(100 + i, b.setContentTitle("Secreto " + i).setContentText("Texto secreto").build());
                break;
            case "mas":
                nm.notify(99 + in.getIntExtra("n", 1), b.setContentTitle("Secreto nuevo").setContentText("Texto secreto").build());
                break;
            case "perdida":
                nm.notify(5, b.setContentTitle("Llamada perdida").setCategory(Notification.CATEGORY_MISSED_CALL).setNumber(in.getIntExtra("n", 1)).build());
                break;
            case "clima":
                Widget.grados = in.getIntExtra("n", 21);
                Widget.dice = in.getStringExtra("t") == null ? "Soleado" : in.getStringExtra("t");
                android.appwidget.AppWidgetManager m = android.appwidget.AppWidgetManager.getInstance(c);
                for (android.appwidget.AppWidgetProviderInfo i : m.getInstalledProvidersForPackage(c.getPackageName(), null))
                    new Widget().onUpdate(c, m, m.getAppWidgetIds(i.provider));
                break;
            case "ruta":
                Bitmap a = Bitmap.createBitmap(96, 96, Bitmap.Config.ARGB_8888);
                Paint p = new Paint(1);
                p.setColor(Color.WHITE); p.setStyle(Paint.Style.STROKE); p.setStrokeWidth(12);
                Path w = new Path(); w.moveTo(28, 86); w.lineTo(28, 36); w.lineTo(80, 36); w.moveTo(60, 16); w.lineTo(80, 36); w.lineTo(60, 56);
                new Canvas(a).drawPath(w, p);
                nm.notify(1, b.setContentTitle(in.getStringExtra("t") == null ? "450 m · Gira a la derecha" : in.getStringExtra("t"))
                        .setContentText("Av. de prueba").setSubText("8:45 p. m. · 3.2 km").setOngoing(true)
                        .setCategory(Notification.CATEGORY_NAVIGATION).setLargeIcon(Icon.createWithBitmap(a))
                        .setProgress(100, in.getIntExtra("n", 35), false).build());
                break;
            case "musica":
            case "pausa":
                if (session == null) {
                    session = new MediaSession(c.getApplicationContext(), "prueba");
                    session.setCallback(new MediaSession.Callback() {
                        @Override public void onPause() { estado(PlaybackState.STATE_PAUSED); }
                        @Override public void onPlay() { estado(PlaybackState.STATE_PLAYING); }
                    }, new Handler(Looper.getMainLooper()));
                }
                Bitmap art = Bitmap.createBitmap(640, 640, Bitmap.Config.ARGB_8888);
                Canvas k = new Canvas(art);
                Paint g = new Paint(1);
                g.setShader(new LinearGradient(0, 0, 0, 640, new int[] {0xFF4A185C, 0xFFD6406E, 0xFFFF965C}, null, Shader.TileMode.CLAMP));
                k.drawPaint(g);
                g.setShader(null); g.setColor(0xFFFFBE96); k.drawCircle(400, 280, 110, g);
                String t = in.getStringExtra("t");
                session.setMetadata(new MediaMetadata.Builder()
                        .putString(MediaMetadata.METADATA_KEY_TITLE, t == null ? "Vuelo nocturno (versión en vivo de prueba)" : t)
                        .putString(MediaMetadata.METADATA_KEY_ARTIST, "Canción de ejemplo")
                        .putBitmap(MediaMetadata.METADATA_KEY_ART, art).build());
                estado(q.equals("musica") ? PlaybackState.STATE_PLAYING : PlaybackState.STATE_PAUSED);
                session.setActive(true);
                nm.notify(2, b.setContentTitle("Música").setOngoing(true)
                        .setStyle(new Notification.MediaStyle().setMediaSession(session.getSessionToken())).build());
                break;
            case "fondo":
                try {
                    Bitmap f = Bitmap.createBitmap(720, 1600, Bitmap.Config.ARGB_8888);
                    Paint n = new Paint();
                    n.setShader(new LinearGradient(0, 0, 300, 1600, new int[] {0xFF1C2540, 0xFF3A4580, 0xFF101428}, null, Shader.TileMode.CLAMP));
                    new Canvas(f).drawPaint(n);
                    WallpaperManager.getInstance(c).setBitmap(f);
                } catch (Exception e) { android.util.Log.i("prueba", "fondo", e); }
                break;
            case "linterna":
                try {
                    android.hardware.camera2.CameraManager cm = c.getSystemService(android.hardware.camera2.CameraManager.class);
                    for (String id : cm.getCameraIdList())
                        if (Boolean.TRUE.equals(cm.getCameraCharacteristics(id).get(android.hardware.camera2.CameraCharacteristics.FLASH_INFO_AVAILABLE))) {
                            cm.setTorchMode(id, in.getIntExtra("n", 1) == 1);
                            android.util.Log.i("prueba", "linterna " + id);
                        }
                } catch (Exception e) { android.util.Log.i("prueba", "linterna", e); }
                break;
            default:
                nm.cancelAll();
                if (session != null) { session.release(); session = null; }
        }
    }

    static void estado(int s) {
        session.setPlaybackState(new PlaybackState.Builder().setState(s, 1000, 1f)
                .setActions(PlaybackState.ACTION_PLAY | PlaybackState.ACTION_PAUSE | PlaybackState.ACTION_SKIP_TO_NEXT).build());
    }
}

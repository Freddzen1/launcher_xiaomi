package prueba;

import android.app.*;
import android.content.*;
import android.graphics.*;
import android.graphics.drawable.Icon;
import android.media.MediaMetadata;
import android.media.session.*;
import android.os.*;

/** Hace de Maps o de un reproductor cuando se lo piden por adb. */
public class Orden extends BroadcastReceiver {
    static MediaSession session;
    static int cancion;
    static final String[][] CANCIONES = {{"Your Spell", "Bad Computer"}, {"Vuelo nocturno sobre la ciudad dormida", "Canción de ejemplo con nombre largo"}};
    static String dice = "";

    @Override
    public void onReceive(Context c, Intent in) {
        NotificationManager nm = c.getSystemService(NotificationManager.class);
        nm.createNotificationChannel(new NotificationChannel("c", "Prueba", NotificationManager.IMPORTANCE_LOW));
        hacer(c, nm, in);
    }

    /** También lo llama Ruta, que corre como el Maps que ya trae el celular virtual. */
    static void hacer(Context c, NotificationManager nm, Intent in) {
        String q = String.valueOf(in.getStringExtra("q"));
        int icon = android.R.drawable.ic_menu_directions;
        Notification.Builder b = new Notification.Builder(c, "c").setSmallIcon(icon);
        switch (q) {
            case "ruta": {
                Bitmap a = Bitmap.createBitmap(96, 96, Bitmap.Config.ARGB_8888);
                Paint p = new Paint(1);
                p.setColor(Color.BLACK); p.setStyle(Paint.Style.STROKE); p.setStrokeWidth(10); p.setStrokeCap(Paint.Cap.ROUND); p.setStrokeJoin(Paint.Join.ROUND);
                Path w = new Path();
                if (in.getIntExtra("a", 0) == 0) { w.moveTo(72, 84); w.lineTo(72, 36); w.lineTo(18, 36); w.moveTo(36, 18); w.lineTo(18, 36); w.lineTo(36, 54); }
                else { w.moveTo(48, 86); w.lineTo(48, 14); w.moveTo(28, 34); w.lineTo(48, 14); w.lineTo(68, 34); }
                new Canvas(a).drawPath(w, p);
                int av = in.getIntExtra("p", -1);
                PendingIntent pi = PendingIntent.getBroadcast(c, 7, new Intent().setClassName("prueba.musica", "prueba.Orden").addFlags(Intent.FLAG_INCLUDE_STOPPED_PACKAGES).putExtra("q", "salir"), PendingIntent.FLAG_IMMUTABLE | PendingIntent.FLAG_UPDATE_CURRENT);
                PendingIntent ver = PendingIntent.getActivity(c, 8, new Intent().setClassName("prueba.ala", "prueba.Pantalla"), PendingIntent.FLAG_IMMUTABLE);
                b.setContentTitle(in.getStringExtra("t")).setContentText(in.getStringExtra("x")).setSubText(in.getStringExtra("s"))
                        .setOngoing(true).setCategory(Notification.CATEGORY_NAVIGATION).setLargeIcon(Icon.createWithBitmap(a)).setContentIntent(ver)
                        .addAction(new Notification.Action.Builder(Icon.createWithResource("android", icon), "Salir de la navegación", pi).build());
                if (av >= 0 && Build.VERSION.SDK_INT >= 36) barra(b, av);
                else if (av >= 0) b.setProgress(100, av, false);
                nm.notify(1, b.build());
                break;
            }
            case "rara": {
                // Avisos que podrían romper la lectura.
                int k = in.getIntExtra("n", 0);
                b.setOngoing(true).setCategory(Notification.CATEGORY_NAVIGATION).setContentTitle(k == 0 ? "" : k == 1 ? "999999999999999999999 km · 25:99" : "300 m");
                if (k == 1) b.setProgress(-5, 90, false).setSubText("99:99 p. m. · ∞ km · min");
                if (k == 2) b.setLargeIcon(Icon.createWithResource("no.existe", 123456));
                if (k == 3) { StringBuilder s = new StringBuilder(); for (int i = 0; i < 400; i++) s.append("Avenida larguísima "); b.setContentText(s); }
                if (k == 4) { Bundle e = new Bundle(); e.putString("android.progressMax", "hola"); e.putString("android.template", "android.app.Notification$ProgressStyle"); e.putInt("android.subText", 4); b.addExtras(e); }
                nm.notify(1, b.build());
                break;
            }
            case "salir": android.util.Log.i("prueba", "salir de la navegación"); nm.cancel(1); break;
            case "musica":
                if (session == null) {
                    session = new MediaSession(c.getApplicationContext(), "prueba");
                    session.setCallback(new MediaSession.Callback() {
                        @Override public void onPause() { android.util.Log.i("prueba", "pausa"); estado(false); }
                        @Override public void onPlay() { android.util.Log.i("prueba", "sigue"); estado(true); }
                        @Override public void onSkipToNext() { android.util.Log.i("prueba", "siguiente"); cancion++; datos(); estado(true); }
                        @Override public void onSkipToPrevious() { android.util.Log.i("prueba", "anterior"); cancion++; datos(); estado(true); }
                    }, new Handler(Looper.getMainLooper()));
                }
                cancion = in.getIntExtra("n", 0);
                extras = in.getIntExtra("e", 2);
                datos(); estado(in.getIntExtra("suena", 1) == 1); session.setActive(true);
                nm.notify(2, b.setContentTitle("Música").setOngoing(true).setStyle(new Notification.MediaStyle().setMediaSession(session.getSessionToken())).build());
                break;
            default:
                nm.cancelAll();
                if (session != null) { session.release(); session = null; }
        }
    }

    static int extras = 2;

    @android.annotation.TargetApi(36)
    static void barra(Notification.Builder b, int av) {
        b.setStyle(new Notification.ProgressStyle().setProgressSegments(java.util.Arrays.asList(new Notification.ProgressStyle.Segment(40), new Notification.ProgressStyle.Segment(60))).setProgress(av));
    }

    static void datos() {
        Bitmap art = Bitmap.createBitmap(640, 640, Bitmap.Config.ARGB_8888);
        Canvas k = new Canvas(art);
        Paint g = new Paint(1);
        int i = cancion % 2;
        g.setShader(new LinearGradient(0, 0, 0, 640, i == 0 ? new int[] {0xFFB8C4D4, 0xFFDDE4EC, 0xFF8FA0B4} : new int[] {0xFF4A185C, 0xFFD6406E, 0xFFFF965C}, null, Shader.TileMode.CLAMP));
        k.drawPaint(g); g.setShader(null);
        g.setColor(i == 0 ? 0xFFD8405A : 0xFFFFBE96); k.drawCircle(i == 0 ? 330 : 400, 210, 90, g);
        g.setColor(0xFF39424F); k.drawRect(90, 100, 140, 640, g); k.drawRect(500, 100, 545, 520, g);
        session.setMetadata(new MediaMetadata.Builder().putString(MediaMetadata.METADATA_KEY_TITLE, CANCIONES[i][0]).putString(MediaMetadata.METADATA_KEY_ARTIST, CANCIONES[i][1])
                .putLong(MediaMetadata.METADATA_KEY_DURATION, 200000).putBitmap(MediaMetadata.METADATA_KEY_ART, art).build());
    }

    static void estado(boolean suena) {
        PlaybackState.Builder p = new PlaybackState.Builder().setState(suena ? PlaybackState.STATE_PLAYING : PlaybackState.STATE_PAUSED, 80000, suena ? 1f : 0f)
                .setActions(PlaybackState.ACTION_PLAY | PlaybackState.ACTION_PAUSE | PlaybackState.ACTION_SKIP_TO_NEXT | PlaybackState.ACTION_SKIP_TO_PREVIOUS | PlaybackState.ACTION_SEEK_TO);
        if (extras > 0) p.addCustomAction("gusta", "Me gusta", android.R.drawable.btn_star_big_on);
        if (extras > 1) p.addCustomAction("azar", "Aleatorio", android.R.drawable.ic_menu_rotate);
        session.setPlaybackState(p.build());
    }
}

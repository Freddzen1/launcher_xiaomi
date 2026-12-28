package prueba;
import android.app.*; import android.graphics.*; import android.os.*; import android.util.*;
/** Pone un fondo de pantalla dibujado aquí mismo: noche, claro, blanco o medio. */
public class Fondo extends Activity {
  @Override protected void onCreate(Bundle b) {
    super.onCreate(b);
    String que = getIntent().getStringExtra("que");
    int w = 1080, h = 2400; Bitmap m = Bitmap.createBitmap(w, h, Bitmap.Config.ARGB_8888); Canvas c = new Canvas(m); Paint p = new Paint(1);
    int[] k = "claro".equals(que) ? new int[]{0xFFFFF6E8, 0xFFFFFFFF, 0xFF8FD3F4, 0xFFFFC98B, 0xFFF7B7C8, 0xFFCDEFC0}
        : "blanco".equals(que) ? new int[]{0xFFFFFFFF, 0xFFFFFFFF}
        : "medio".equals(que) ? new int[]{0xFF7A7F80, 0xFF9A8A78, 0xFF5E6E7A, 0xFF8C8C8C, 0xFF6B7F6B}
        : new int[]{0xFF10152E, 0xFF6E5DA8, 0xFF1E5A6B, 0xFFB0A6C8, 0xFF2A1E55, 0xFF9C8F86};
    c.drawColor(k[0]); java.util.Random r = new java.util.Random(7);
    for (int i = 0; i < 60; i++) { p.setColor(k[1 + r.nextInt(k.length - 1)]); c.drawCircle(r.nextInt(w), r.nextInt(h), 40 + r.nextInt(170), p); }
    p.setColor("noche".equals(que) ? 0xFFFFFFFF : 0xFF303030); p.setStrokeWidth(5);
    if (!"blanco".equals(que)) for (int i = 0; i < 24; i++) c.drawLine(r.nextInt(w), r.nextInt(h), r.nextInt(w), r.nextInt(h), p);
    try { WallpaperManager.getInstance(this).setBitmap(m); Log.i("prueba", "fondo " + que); } catch (Exception e) { Log.e("prueba", "fondo", e); }
    finish();
  }
}

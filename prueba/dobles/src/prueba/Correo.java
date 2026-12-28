package prueba;

import android.content.*;
import android.database.*;
import android.net.Uri;

/** Hace de la puerta de Gmail: cuántas conversaciones sin leer hay por etiqueta. */
public class Correo extends ContentProvider {
    public boolean onCreate() { return true; }
    public Cursor query(Uri u, String[] p, String s, String[] a, String o) {
        MatrixCursor c = new MatrixCursor(new String[] {"canonicalName", "numUnreadConversations"});
        c.addRow(new Object[] {"^i", 21});
        c.addRow(new Object[] {"^sq_ig_i_personal", 2});
        return c;
    }
    public String getType(Uri u) { return null; }
    public Uri insert(Uri u, ContentValues v) { return null; }
    public int delete(Uri u, String s, String[] a) { return 0; }
    public int update(Uri u, ContentValues v, String s, String[] a) { return 0; }
}

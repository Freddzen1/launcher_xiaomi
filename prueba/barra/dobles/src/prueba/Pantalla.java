package prueba;
import android.app.Activity; import android.os.Bundle; import android.widget.TextView;
public class Pantalla extends Activity {
    @Override protected void onCreate(Bundle b) {
        super.onCreate(b);
        TextView t = new TextView(this); t.setTextSize(24); t.setPadding(60, 300, 60, 60);
        t.setText(getPackageName() + "\n" + getIntent()); setContentView(t);
        android.util.Log.i("prueba", "abierta " + getPackageName() + " " + getIntent() + " " + getIntent().getExtras());
    }
}

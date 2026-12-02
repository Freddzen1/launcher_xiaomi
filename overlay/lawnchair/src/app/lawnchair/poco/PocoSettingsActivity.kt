package app.lawnchair.poco

import android.app.Activity
import android.content.Intent
import android.os.Bundle
import android.provider.Settings
import android.util.TypedValue
import android.view.Gravity
import android.widget.Button
import android.widget.LinearLayout
import android.widget.ScrollView
import android.widget.TextView

/**
 * Ajustes del modo encima de POCO (se abre desde Accesibilidad › Lawnchair ›
 * Ajustes): si está activo, qué launcher del sistema detectó y la última
 * ventana que vio.
 */
class PocoSettingsActivity : Activity() {

    private lateinit var status: TextView

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        val pad = dp(24)
        val column = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
            setPadding(pad, pad * 2, pad, pad)
        }
        column.addView(TextView(this).apply {
            text = getString(R_STRING_TITLE)
            setTextSize(TypedValue.COMPLEX_UNIT_SP, 24f)
        })
        column.addView(TextView(this).apply {
            text = getString(R_STRING_HELP)
            setTextSize(TypedValue.COMPLEX_UNIT_SP, 15f)
            setPadding(0, dp(12), 0, dp(12))
        })
        status = TextView(this).apply {
            setTextSize(TypedValue.COMPLEX_UNIT_SP, 14f)
            setPadding(0, dp(8), 0, dp(16))
        }
        column.addView(status)
        column.addView(Button(this).apply {
            text = getString(R_STRING_OPEN_A11Y)
            gravity = Gravity.CENTER
            setOnClickListener {
                startActivity(Intent(Settings.ACTION_ACCESSIBILITY_SETTINGS))
            }
        })
        setContentView(ScrollView(this).apply { addView(column) })
    }

    override fun onResume() {
        super.onResume()
        val on = PocoOverlayService.isEnabled(this)
        status.text = buildString {
            append(if (on) "✅ Activo" else "⭕ Apagado")
            append("\n\nLauncher del sistema:\n")
            append(PocoPrefs.systemHome(this@PocoSettingsActivity))
            append("\n\nÚltimas ventanas vistas:\n")
            append(PocoPrefs.lastSeen(this@PocoSettingsActivity))
            append("\n\nVistas de POCO la última vez:\n")
            append(PocoPrefs.ids(this@PocoSettingsActivity))
        }
    }

    private fun dp(v: Int) = (v * resources.displayMetrics.density).toInt()

    private val R_STRING_TITLE get() = resources.getIdentifier("poco_overlay_title", "string", packageName)
    private val R_STRING_HELP get() = resources.getIdentifier("poco_overlay_help", "string", packageName)
    private val R_STRING_OPEN_A11Y get() = resources.getIdentifier("poco_overlay_open_a11y", "string", packageName)
}

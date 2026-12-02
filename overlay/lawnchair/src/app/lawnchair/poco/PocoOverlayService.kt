package app.lawnchair.poco

import android.accessibilityservice.AccessibilityService
import android.app.ActivityOptions
import android.content.ComponentName
import android.content.Context
import android.content.Intent
import android.content.pm.PackageManager
import android.os.SystemClock
import android.view.accessibility.AccessibilityEvent

/**
 * Modo encima de POCO: el launcher del sistema (POCO/HyperOS) sigue siendo el
 * predeterminado —así los gestos de pantalla completa funcionan—, y cada vez
 * que aparece su inicio, este servicio abre Lawnchair encima al instante.
 */
class PocoOverlayService : AccessibilityService() {

    private var systemHome: String? = null
    private var systemHomeClass: String? = null
    private var lastLaunch = 0L

    override fun onServiceConnected() {
        resolveSystemHome()
    }

    override fun onAccessibilityEvent(event: AccessibilityEvent?) {
        if (event?.eventType != AccessibilityEvent.TYPE_WINDOW_STATE_CHANGED) return
        val pkg = event.packageName?.toString() ?: return
        val cls = event.className?.toString().orEmpty()
        PocoPrefs.saveLastSeen(this, pkg, cls)
        if (systemHome == null) resolveSystemHome()
        if (pkg != systemHome || pkg == packageName) return
        // Recientes de POCO vive dentro de su launcher: ahí no se toca nada.
        if (RECENTS.any { cls.contains(it, ignoreCase = true) }) return
        val now = SystemClock.uptimeMillis()
        if (now - lastLaunch < DEBOUNCE_MS) return
        lastLaunch = now
        openLawnchair()
    }

    override fun onInterrupt() = Unit

    private fun openLawnchair() {
        val intent = Intent(Intent.ACTION_MAIN)
            .addCategory(Intent.CATEGORY_HOME)
            .setComponent(ComponentName(this, LAUNCHER_CLASS))
            .addFlags(
                Intent.FLAG_ACTIVITY_NEW_TASK or
                    Intent.FLAG_ACTIVITY_RESET_TASK_IF_NEEDED or
                    Intent.FLAG_ACTIVITY_NO_ANIMATION,
            )
        try {
            // Sin animación, para que se note lo menos posible el cambio.
            startActivity(intent, ActivityOptions.makeCustomAnimation(this, 0, 0).toBundle())
        } catch (_: Exception) {
        }
    }

    private fun resolveSystemHome() {
        val info = packageManager.resolveActivity(
            Intent(Intent.ACTION_MAIN).addCategory(Intent.CATEGORY_HOME),
            PackageManager.MATCH_DEFAULT_ONLY,
        )?.activityInfo
        // Sin launcher predeterminado elegido sale el selector de Android: nada.
        if (info == null || info.packageName == "android") {
            systemHome = null
            return
        }
        systemHome = info.packageName
        systemHomeClass = info.name
        PocoPrefs.saveSystemHome(this, info.packageName, info.name)
    }

    companion object {
        const val LAUNCHER_CLASS = "app.lawnchair.LawnchairLauncher"
        private const val DEBOUNCE_MS = 400L
        private val RECENTS = listOf("recent", "overview", "taskview")

        fun isEnabled(context: Context): Boolean {
            val enabled = android.provider.Settings.Secure.getString(
                context.contentResolver,
                android.provider.Settings.Secure.ENABLED_ACCESSIBILITY_SERVICES,
            ).orEmpty()
            val me = ComponentName(context, PocoOverlayService::class.java).flattenToString()
            return enabled.split(':').any { it.equals(me, ignoreCase = true) }
        }
    }
}

/** Lo último que vio el servicio, para ajustar el modo si algo no cuadra. */
object PocoPrefs {
    private const val NAME = "poco_overlay"

    fun saveLastSeen(context: Context, pkg: String, cls: String) {
        context.getSharedPreferences(NAME, Context.MODE_PRIVATE).edit()
            .putString("last_seen", "$pkg\n$cls").apply()
    }

    fun saveSystemHome(context: Context, pkg: String, cls: String) {
        context.getSharedPreferences(NAME, Context.MODE_PRIVATE).edit()
            .putString("system_home", "$pkg\n$cls").apply()
    }

    fun lastSeen(context: Context): String =
        context.getSharedPreferences(NAME, Context.MODE_PRIVATE).getString("last_seen", "—") ?: "—"

    fun systemHome(context: Context): String =
        context.getSharedPreferences(NAME, Context.MODE_PRIVATE).getString("system_home", "—") ?: "—"
}

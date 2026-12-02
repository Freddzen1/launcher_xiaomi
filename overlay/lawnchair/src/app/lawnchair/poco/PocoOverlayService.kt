package app.lawnchair.poco

import android.accessibilityservice.AccessibilityService
import android.app.ActivityOptions
import android.content.ComponentName
import android.content.Context
import android.content.Intent
import android.content.pm.PackageManager
import android.os.Handler
import android.os.Looper
import android.os.SystemClock
import android.view.accessibility.AccessibilityEvent
import android.view.accessibility.AccessibilityNodeInfo

/**
 * Modo encima de POCO: el launcher del sistema (POCO/HyperOS) sigue siendo el
 * predeterminado —así los gestos de pantalla completa funcionan—, y cada vez
 * que aparece su inicio, este servicio abre Lawnchair encima al instante.
 */
class PocoOverlayService : AccessibilityService() {

    private var systemHome: String? = null
    private var systemHomeClass: String? = null
    private var lastLaunch = 0L
    private val main = Handler(Looper.getMainLooper())
    private var pending: Runnable? = null

    override fun onServiceConnected() {
        resolveSystemHome()
    }

    override fun onAccessibilityEvent(event: AccessibilityEvent?) {
        if (event?.eventType != AccessibilityEvent.TYPE_WINDOW_STATE_CHANGED) return
        val pkg = event.packageName?.toString() ?: return
        val cls = event.className?.toString().orEmpty()
        PocoPrefs.addSeen(this, pkg, cls)
        if (systemHome == null) resolveSystemHome()
        pending?.let { main.removeCallbacks(it) }
        pending = null
        if (pkg != systemHome || pkg == packageName) return
        // Recientes de POCO vive dentro de su launcher: ahí no se toca nada.
        if (RECENTS.any { cls.contains(it, ignoreCase = true) }) return
        // Inicio y Recientes son la misma ventana en HyperOS: se espera un
        // instante y se mira si lo que hay en pantalla son las tarjetas de
        // Recientes.
        val check = Runnable {
            pending = null
            val ids = screenIds()
            PocoPrefs.saveIds(this, ids)
            if (ids.any { id -> RECENTS.any { id.contains(it, ignoreCase = true) } }) {
                PocoPrefs.addSeen(this, pkg, "→ Recientes: no se abre Lawnchair")
                return@Runnable
            }
            val now = SystemClock.uptimeMillis()
            if (now - lastLaunch < DEBOUNCE_MS) return@Runnable
            lastLaunch = now
            openLawnchair()
        }
        pending = check
        main.postDelayed(check, CHECK_DELAY_MS)
    }

    /** Los ids de las vistas que hay ahora en pantalla (sin leer textos). */
    private fun screenIds(): List<String> {
        val found = LinkedHashSet<String>()
        fun walk(node: AccessibilityNodeInfo?, depth: Int) {
            if (node == null || depth > 12 || found.size > 80) return
            node.viewIdResourceName?.substringAfter(":id/")?.let { found.add(it) }
            for (i in 0 until node.childCount) walk(node.getChild(i), depth + 1)
        }
        try {
            windows.forEach { walk(it.root, 0) }
        } catch (_: Exception) {
            walk(rootInActiveWindow, 0)
        }
        return found.toList()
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
        private const val CHECK_DELAY_MS = 180L
        private val RECENTS = listOf("recent", "overview", "taskview", "task_view", "clearAnim", "clear_all")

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

    /** Las últimas ventanas vistas (las 8 más nuevas primero). */
    fun addSeen(context: Context, pkg: String, cls: String) {
        val prefs = context.getSharedPreferences(NAME, Context.MODE_PRIVATE)
        val old = prefs.getString("last_seen", "").orEmpty().split("\n").filter { it.isNotBlank() }
        val list = (listOf("$pkg · $cls") + old).take(8)
        prefs.edit().putString("last_seen", list.joinToString("\n")).apply()
    }

    fun saveIds(context: Context, ids: List<String>) {
        context.getSharedPreferences(NAME, Context.MODE_PRIVATE).edit()
            .putString("ids", ids.take(40).joinToString(", ")).apply()
    }

    fun saveSystemHome(context: Context, pkg: String, cls: String) {
        context.getSharedPreferences(NAME, Context.MODE_PRIVATE).edit()
            .putString("system_home", "$pkg\n$cls").apply()
    }

    fun lastSeen(context: Context): String =
        context.getSharedPreferences(NAME, Context.MODE_PRIVATE).getString("last_seen", "—") ?: "—"

    fun ids(context: Context): String =
        context.getSharedPreferences(NAME, Context.MODE_PRIVATE).getString("ids", "—") ?: "—"

    fun systemHome(context: Context): String =
        context.getSharedPreferences(NAME, Context.MODE_PRIVATE).getString("system_home", "—") ?: "—"
}

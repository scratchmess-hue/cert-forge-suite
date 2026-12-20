package com.certforge.hcip5gcore.ui.theme

import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Typography
import androidx.compose.material3.darkColorScheme
import androidx.compose.runtime.Composable
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.text.TextStyle
import androidx.compose.ui.text.font.FontFamily
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.sp

val NocSlateBg = Color(0xFF0B1220)
val NocSurface = Color(0xFF121C2E)
val NocCard = Color(0xFF1A2842)
val SignalCyan = Color(0xFF00E5FF)
val SignalAmber = Color(0xFFFFB300)
val SignalEmerald = Color(0xFF00E676)
val SignalRed = Color(0xFFFF5252)
val NocTextPrimary = Color(0xFFEAF2FF)
val NocTextMuted = Color(0xFF93A8C8)

private val Core5GColorScheme = darkColorScheme(
    primary = SignalCyan,
    onPrimary = Color(0xFF041421),
    secondary = SignalAmber,
    onSecondary = Color(0xFF1D1300),
    tertiary = SignalEmerald,
    background = NocSlateBg,
    onBackground = NocTextPrimary,
    surface = NocSurface,
    onSurface = NocTextPrimary,
    surfaceVariant = NocCard,
    onSurfaceVariant = NocTextMuted,
    error = SignalRed,
)

private val Core5GTypography = Typography(
    headlineSmall = TextStyle(fontFamily = FontFamily.Monospace, fontWeight = FontWeight.Bold, fontSize = 20.sp, letterSpacing = 0.5.sp),
    titleMedium = TextStyle(fontFamily = FontFamily.SansSerif, fontWeight = FontWeight.SemiBold, fontSize = 16.sp),
    bodyMedium = TextStyle(fontFamily = FontFamily.SansSerif, fontSize = 14.sp, lineHeight = 20.sp),
    labelMedium = TextStyle(fontFamily = FontFamily.Monospace, fontWeight = FontWeight.Medium, fontSize = 12.sp),
)

@Composable
fun Core5GTheme(content: @Composable () -> Unit) {
    MaterialTheme(
        colorScheme = Core5GColorScheme,
        typography = Core5GTypography,
        content = content,
    )
}

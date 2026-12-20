package com.certforge.gcpagentic.ui.theme

import androidx.compose.material3.*
import androidx.compose.runtime.Composable
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.text.TextStyle
import androidx.compose.ui.text.font.FontFamily
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.sp

val BlueprintBlue = Color(0xFF2563EB)
val CloudTeal = Color(0xFF00BFA5)
val CloudSky = Color(0xFF38BDF8)
val CloudAmber = Color(0xFFF59E0B)
val CloudRed = Color(0xFFEF4444)
val CloudGreen = Color(0xFF10B981)

private val DarkStudioScheme = darkColorScheme(
    primary = CloudSky,
    onPrimary = Color(0xFF06162E),
    secondary = CloudTeal,
    onSecondary = Color(0xFF00211B),
    tertiary = CloudGreen,
    background = Color(0xFF0B1E3D),
    onBackground = Color(0xFFEAF3FF),
    surface = Color(0xFF102850),
    onSurface = Color(0xFFEAF3FF),
    surfaceVariant = Color(0xFF173566),
    onSurfaceVariant = Color(0xFFA7C1E6),
    error = CloudRed,
)

private val LightStudioScheme = lightColorScheme(
    primary = BlueprintBlue,
    onPrimary = Color.White,
    secondary = Color(0xFF00897B),
    onSecondary = Color.White,
    tertiary = Color(0xFF059669),
    background = Color(0xFFF4F7FB),
    onBackground = Color(0xFF0F172A),
    surface = Color.White,
    onSurface = Color(0xFF0F172A),
    surfaceVariant = Color(0xFFE6EEF9),
    onSurfaceVariant = Color(0xFF475569),
    error = Color(0xFFDC2626),
)

private val StudioTypography = Typography(
    headlineSmall = TextStyle(fontFamily = FontFamily.SansSerif, fontWeight = FontWeight.Bold, fontSize = 20.sp),
    titleMedium = TextStyle(fontFamily = FontFamily.SansSerif, fontWeight = FontWeight.SemiBold, fontSize = 16.sp),
    bodyMedium = TextStyle(fontFamily = FontFamily.SansSerif, fontSize = 14.sp, lineHeight = 20.sp),
    labelMedium = TextStyle(fontFamily = FontFamily.Monospace, fontWeight = FontWeight.Medium, fontSize = 11.sp),
)

@Composable
fun AgenticTheme(darkStudio: Boolean, content: @Composable () -> Unit) {
    MaterialTheme(
        colorScheme = if (darkStudio) DarkStudioScheme else LightStudioScheme,
        typography = StudioTypography,
        content = content,
    )
}

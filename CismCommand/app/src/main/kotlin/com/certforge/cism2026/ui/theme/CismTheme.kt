package com.certforge.cism2026.ui.theme

import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Typography
import androidx.compose.material3.darkColorScheme
import androidx.compose.runtime.Composable
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.text.TextStyle
import androidx.compose.ui.text.font.FontFamily
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.sp

val ExecCharcoal = Color(0xFF121622)
val ExecNavy = Color(0xFF1A2540)
val ExecCard = Color(0xFF212E4F)
val ExecGold = Color(0xFFD4AF37)
val ExecSoftGold = Color(0xFFF3D98B)
val ExecIvory = Color(0xFFF5F3EC)
val ExecMuted = Color(0xFFA7B2C9)
val ExecEmerald = Color(0xFF22C55E)
val ExecCrimson = Color(0xFFE11D48)

private val CismColorScheme = darkColorScheme(
    primary = ExecGold,
    onPrimary = Color(0xFF191300),
    secondary = ExecSoftGold,
    onSecondary = Color(0xFF1A1506),
    tertiary = ExecEmerald,
    background = ExecCharcoal,
    onBackground = ExecIvory,
    surface = ExecNavy,
    onSurface = ExecIvory,
    surfaceVariant = ExecCard,
    onSurfaceVariant = ExecMuted,
    error = ExecCrimson,
)

private val CismTypography = Typography(
    headlineSmall = TextStyle(fontFamily = FontFamily.Serif, fontWeight = FontWeight.Bold, fontSize = 21.sp),
    titleMedium = TextStyle(fontFamily = FontFamily.Serif, fontWeight = FontWeight.SemiBold, fontSize = 17.sp),
    bodyMedium = TextStyle(fontFamily = FontFamily.SansSerif, fontSize = 14.sp, lineHeight = 21.sp),
    labelMedium = TextStyle(fontFamily = FontFamily.SansSerif, fontWeight = FontWeight.SemiBold, fontSize = 12.sp),
)

@Composable
fun CismTheme(content: @Composable () -> Unit) {
    MaterialTheme(colorScheme = CismColorScheme, typography = CismTypography, content = content)
}

package com.certforge.ccnpnexus.ui.theme

import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Typography
import androidx.compose.material3.darkColorScheme
import androidx.compose.runtime.Composable
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.text.TextStyle
import androidx.compose.ui.text.font.FontFamily
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.sp

val TermBg = Color(0xFF0D1117)
val TermSurface = Color(0xFF161B22)
val TermCard = Color(0xFF1E2633)
val CiscoCobalt = Color(0xFF0284C7)
val CiscoSky = Color(0xFF38BDF8)
val TermEmerald = Color(0xFF10B981)
val PacketOrange = Color(0xFFF97316)
val PacketRed = Color(0xFFEF4444)
val TermText = Color(0xFFE6EDF3)
val TermMuted = Color(0xFF8B949E)

private val CcnpColorScheme = darkColorScheme(
    primary = CiscoSky,
    onPrimary = Color(0xFF031522),
    secondary = TermEmerald,
    onSecondary = Color(0xFF022015),
    tertiary = PacketOrange,
    background = TermBg,
    onBackground = TermText,
    surface = TermSurface,
    onSurface = TermText,
    surfaceVariant = TermCard,
    onSurfaceVariant = TermMuted,
    error = PacketRed,
)

private val CcnpTypography = Typography(
    headlineSmall = TextStyle(fontFamily = FontFamily.Monospace, fontWeight = FontWeight.Bold, fontSize = 19.sp),
    titleMedium = TextStyle(fontFamily = FontFamily.SansSerif, fontWeight = FontWeight.SemiBold, fontSize = 16.sp),
    bodyMedium = TextStyle(fontFamily = FontFamily.SansSerif, fontSize = 14.sp, lineHeight = 20.sp),
    labelMedium = TextStyle(fontFamily = FontFamily.Monospace, fontWeight = FontWeight.Medium, fontSize = 11.sp),
)

@Composable
fun CcnpTheme(content: @Composable () -> Unit) {
    MaterialTheme(colorScheme = CcnpColorScheme, typography = CcnpTypography, content = content)
}

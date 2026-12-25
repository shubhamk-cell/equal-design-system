// Equal design system · component code for Jetpack Compose. This file lives in the design system repository at
// code/compose/EqualKitBridge.kt. Change it there: every other copy (the equal-ds plugin keeps one) is synced from it.
// Starter code built on the generated tokens: every `EqualTheme.*` name is a token in dist/ (Android resources in
// dist/android/<style>/res). code/README.md says what else it needs. A `// DS component:` line names the component a
// composable is the code for; scripts/code_index.py reads those lines into code/index.json.
//
// ─────────────────────────────────────────────────────────────────────────────────────────────────────────────
// BRIDGE · the ONLY file in this kit that assumes something the generated theme does not emit yet.
//
// kits/generated/compose/EqualTheme.kt (written by scripts/build.py) gives the kit:
//   EqualTheme.colors.*   (color.* tokens)          EqualTheme.dimens.* (Dp lengths, incl. brand.component.button.padding-h-*)
//   EqualTheme.values.*   (opacity.*, brand.component.button.pressed-opacity / pressed-overlay)
//   EqualTheme.text.*     (text.* styles)           EqualTheme.motion.* (Int ms)
// It does NOT emit, so this file stands in for them, once, with the token each stands for:
//   1. the active brand and light/dark (its CompositionLocals are private) → LocalKitBrand / LocalKitDarkTheme via EqualKitTheme
//   2. elevation.* shadows                                                → EqualElevation + Modifier.equalShadow
//   3. brand.component.button.loading-shows-label / label-style-regular / label-style-large (Bool / font weight)
//                                                                         → KitBrand
// When build.py starts emitting any of these, delete it here and point the call sites at the generated name.
// Bridge until build.py emits elevation and brand flags for Compose.
// ─────────────────────────────────────────────────────────────────────────────────────────────────────────────
package `in`.equal.ds.kit

import `in`.equal.ds.EqualBrand
import `in`.equal.ds.EqualTheme
import androidx.compose.foundation.isSystemInDarkTheme
import androidx.compose.material3.LocalMinimumInteractiveComponentSize
import androidx.compose.runtime.Composable
import androidx.compose.runtime.CompositionLocalProvider
import androidx.compose.runtime.Immutable
import androidx.compose.runtime.ReadOnlyComposable
import androidx.compose.runtime.staticCompositionLocalOf
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.drawBehind
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.Paint
import androidx.compose.ui.graphics.Shape
import androidx.compose.ui.graphics.drawOutline
import androidx.compose.ui.graphics.drawscope.drawIntoCanvas
import androidx.compose.ui.graphics.toArgb
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.Dp
import androidx.compose.ui.unit.dp

/** The brand EqualKitTheme was given. EqualTheme keeps its own locals private, so the kit tracks the brand here. */
val LocalKitBrand = staticCompositionLocalOf { EqualBrand.EqualAi }

/** Light or dark, for the few places that pick raw feature art (the voice gradient, the cancel red). */
val LocalKitDarkTheme = staticCompositionLocalOf { false }

// DS helper: the theme wrapper: EqualTheme plus the style and light or dark the code reads
/**
 * Use this in place of EqualTheme in screens that use the kit. It is EqualTheme plus the two locals above, and
 * it sets Material's minimum interactive size to size.control.min-tap-target (44 dp, decision D4) instead of 48.
 */
@Composable
fun EqualKitTheme(
    brand: EqualBrand = EqualBrand.EqualAi,
    darkTheme: Boolean = isSystemInDarkTheme(),
    content: @Composable () -> Unit,
) {
    EqualTheme(brand = brand, darkTheme = darkTheme) {
        CompositionLocalProvider(
            LocalKitBrand provides brand,
            LocalKitDarkTheme provides darkTheme,
            LocalMinimumInteractiveComponentSize provides EqualTheme.dimens.sizeControlMinTapTarget,
            content = content,
        )
    }
}

/** Non-numeric brand tokens build.py does not emit for Compose. Values are the token values, per brand. */
object KitBrand {
    /** brand.component.button.loading-shows-label · Equal AI true (spinner before the label), Messages false (spinner replaces it). */
    val buttonLoadingShowsLabel: Boolean
        @Composable @ReadOnlyComposable get() = LocalKitBrand.current == EqualBrand.EqualAi

    /** brand.component.button.label-style-regular · Equal AI 700, Messages 600. */
    val buttonLabelWeightRegular: FontWeight
        @Composable @ReadOnlyComposable get() = if (LocalKitBrand.current == EqualBrand.EqualAi) FontWeight.W700 else FontWeight.W600

    /** brand.component.button.label-style-large · Equal AI 700, Messages 600. */
    val buttonLabelWeightLarge: FontWeight
        @Composable @ReadOnlyComposable get() = if (LocalKitBrand.current == EqualBrand.EqualAi) FontWeight.W700 else FontWeight.W600
}

@Immutable
data class KitShadowLayer(val color: Color, val x: Dp, val y: Dp, val blur: Dp)

/**
 * elevation.* from tokens.index.json. The DS says Android draws these same shadows, not Material tonal elevation.
 * Bridge until build.py emits elevation for Compose.
 */
enum class EqualElevation(val layers: List<KitShadowLayer>) {
    /** elevation.level1 · #000000@0.08, 0 / 2 / 8 */
    Level1(listOf(KitShadowLayer(Color.Black.copy(alpha = 0.08f), 0.dp, 2.dp, 8.dp))),
    /** elevation.level2 · #000000@0.16, 0 / 4 / 16 */
    Level2(listOf(KitShadowLayer(Color.Black.copy(alpha = 0.16f), 0.dp, 4.dp, 16.dp))),
    /** elevation.level3 · #000000@0.2, 0 / 8 / 32 */
    Level3(listOf(KitShadowLayer(Color.Black.copy(alpha = 0.2f), 0.dp, 8.dp, 32.dp))),
    /** elevation.toast · #000000@0.15, 0 / 4 / 8 */
    Toast(listOf(KitShadowLayer(Color.Black.copy(alpha = 0.15f), 0.dp, 4.dp, 8.dp))),
    /** elevation.thumb · #000000@0.05, 0 / 1 / 2 */
    Thumb(listOf(KitShadowLayer(Color.Black.copy(alpha = 0.05f), 0.dp, 1.dp, 2.dp))),
    /** elevation.chat-pill · #000000@0.08, 0 / 1 / 2 */
    ChatPill(listOf(KitShadowLayer(Color.Black.copy(alpha = 0.08f), 0.dp, 1.dp, 2.dp))),
}

/**
 * Draws the DS shadow layers behind [shape]. A CSS/Figma blur of B is an Android shadow-layer radius of B / 2.
 * Uses Paint.setShadowLayer, which hardware-accelerated canvases support from API 28.
 */
fun Modifier.equalShadow(elevation: EqualElevation, shape: Shape): Modifier = drawBehind {
    val outline = shape.createOutline(size, layoutDirection, this)
    elevation.layers.forEach { layer ->
        drawIntoCanvas { canvas ->
            val paint = Paint()
            paint.asFrameworkPaint().apply {
                isAntiAlias = true
                color = android.graphics.Color.TRANSPARENT
                setShadowLayer(layer.blur.toPx() / 2f, layer.x.toPx(), layer.y.toPx(), layer.color.toArgb())
            }
            canvas.drawOutline(outline, paint)
        }
    }
}

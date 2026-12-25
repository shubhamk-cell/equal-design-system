// Equal design system · component code for Jetpack Compose. This file lives in the design system repository at
// code/compose/KitFoundation.kt. Change it there: every other copy (the equal-ds plugin keeps one) is synced from it.
// Starter code built on the generated tokens: every `EqualTheme.*` name is a token in dist/ (Android resources in
// dist/android/<style>/res). code/README.md says what else it needs. A `// DS component:` line names the component a
// composable is the code for; scripts/code_index.py reads those lines into code/index.json.
//
// Shared helpers for the Equal DS Compose kit: capsule shape, the 44 dp tap target, Reduce Motion, the Equal glyph,
// a pressed-state reader and the light/dark preview wrapper. No token assumptions live here (see EqualKitBridge.kt).
package `in`.equal.ds.kit

import android.content.res.Configuration
import android.provider.Settings
import `in`.equal.ds.EqualBrand
import `in`.equal.ds.EqualTheme
import androidx.compose.foundation.background
import androidx.compose.foundation.interaction.MutableInteractionSource
import androidx.compose.foundation.interaction.collectIsPressedAsState
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.sizeIn
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.runtime.Composable
import androidx.compose.runtime.ReadOnlyComposable
import androidx.compose.runtime.remember
import androidx.compose.ui.Modifier
import androidx.compose.ui.composed
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.SolidColor
import androidx.compose.ui.graphics.vector.ImageVector
import androidx.compose.ui.graphics.vector.addPathNodes
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.tooling.preview.Preview
import androidx.compose.ui.unit.dp

/** A capsule: radius.scale.full (9999). Compose clamps a corner to half the shorter side, so this is a true pill. */
@Composable
@ReadOnlyComposable
fun capsule(): RoundedCornerShape = RoundedCornerShape(EqualTheme.dimens.radiusScaleFull)

/** size.control.min-tap-target (44 dp on both platforms, decision D4) as a minimum width and height. */
fun Modifier.minTapTarget(): Modifier = composed {
    sizeIn(minWidth = EqualTheme.dimens.sizeControlMinTapTarget, minHeight = EqualTheme.dimens.sizeControlMinTapTarget)
}

/** Only a minimum height of size.control.min-tap-target, for controls that are wide already. */
fun Modifier.minTapHeight(): Modifier = composed {
    sizeIn(minHeight = EqualTheme.dimens.sizeControlMinTapTarget)
}

/**
 * Android's "Remove animations" (Developer options / Accessibility) sets the animator duration scale to 0.
 * Components skip scale, shimmer, pulse and spring moves when it is on, and cross-fade or snap instead.
 */
@Composable
fun rememberReduceMotion(): Boolean {
    val context = LocalContext.current
    return remember(context) {
        Settings.Global.getFloat(context.contentResolver, Settings.Global.ANIMATOR_DURATION_SCALE, 1f) == 0f
    }
}

/** True while [interaction] is pressed, or always when [force] is set (previews of the Pressed state). */
@Composable
fun rememberPressed(interaction: MutableInteractionSource, force: Boolean = false): Boolean {
    val live = interaction.collectIsPressedAsState().value
    return force || live
}

/**
 * The Equal six-dot glyph, from assets/brand/equal-glyph-brand.svg (brand art, drawn as its own paths).
 * Tint it with Icon(tint = …).
 */
val EqualGlyph: ImageVector by lazy {
    ImageVector.Builder(
        name = "EqualGlyph",
        defaultWidth = 21.dp, // brand art viewBox
        defaultHeight = 19.dp, // brand art viewBox
        viewportWidth = 21f,
        viewportHeight = 19f,
    )
        .addPath(
            pathData = addPathNodes(
                "M17.2236 0C15.4965 0 14.0666 1.30761 13.7893 3.02191C13.512 1.30723 12.0822 0 10.355 0C8.62785 0 " +
                    "7.19801 1.30761 6.92072 3.02191C6.64342 1.30723 5.21358 0 3.48641 0C1.56101 0 0 1.62371 0 3.62645C0 " +
                    "5.62918 1.56101 7.25289 3.48641 7.25289C5.21358 7.25289 6.64342 5.94528 6.92072 4.23098C7.19801 5.94566 " +
                    "8.62785 7.25289 10.355 7.25289C12.0822 7.25289 13.512 5.94528 13.7893 4.23098C14.0666 5.94566 15.4965 " +
                    "7.25289 17.2236 7.25289C19.149 7.25289 20.71 5.62918 20.71 3.62645C20.71 1.62371 19.149 0 17.2236 0Z",
            ),
            fill = SolidColor(Color.Black),
        )
        .addPath(
            pathData = addPathNodes(
                "M17.2236 10.8975C15.4965 10.8975 14.0666 12.2051 13.7893 13.9194C13.512 12.2047 12.0822 10.8975 10.355 " +
                    "10.8975C8.62785 10.8975 7.19801 12.2051 6.92072 13.9194C6.64342 12.2047 5.21358 10.8975 3.48641 " +
                    "10.8975C1.56101 10.8975 0 12.5212 0 14.5239C0 16.5266 1.56101 18.1504 3.48641 18.1504C5.21358 18.1504 " +
                    "6.64342 16.8427 6.92072 15.1284C7.19801 16.8431 8.62785 18.1504 10.355 18.1504C12.0822 18.1504 13.512 " +
                    "16.8427 13.7893 15.1284C14.0666 16.8431 15.4965 18.1504 17.2236 18.1504C19.149 18.1504 20.71 16.5266 " +
                    "20.71 14.5239C20.71 12.5212 19.149 10.8975 17.2236 10.8975Z",
            ),
            fill = SolidColor(Color.Black),
        )
        .build()
}

/** Every kit preview renders twice: light, and dark (uiMode night, which flips isSystemInDarkTheme()). */
@Preview(name = "Light", showBackground = true, widthDp = 393)
@Preview(name = "Dark", showBackground = true, widthDp = 393, uiMode = Configuration.UI_MODE_NIGHT_YES)
annotation class KitPreviews

// DS helper: the light and dark preview wrapper
/** Wraps a preview in EqualKitTheme on the page colour (color.bg.primary) with the screen margin. */
@Composable
fun KitPreviewSurface(brand: EqualBrand = EqualBrand.EqualAi, content: @Composable () -> Unit) {
    EqualKitTheme(brand = brand) {
        Box(
            Modifier
                .background(EqualTheme.colors.bgPrimary)
                .padding(EqualTheme.dimens.spacingLayoutScreenMargin),
        ) { content() }
    }
}

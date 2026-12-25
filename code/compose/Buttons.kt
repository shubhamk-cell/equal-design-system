// Equal design system · component code for Jetpack Compose. This file lives in the design system repository at
// code/compose/Buttons.kt. Change it there: every other copy (the equal-ds plugin keeps one) is synced from it.
// Starter code built on the generated tokens: every `EqualTheme.*` name is a token in dist/ (Android resources in
// dist/android/<style>/res). code/README.md says what else it needs. A `// DS component:` line names the component a
// composable is the code for; scripts/code_index.py reads those lines into code/index.json.
//
// Buttons · Equal DS "Buttons" page: Button, Icon button, Glass button.
// Spec: assets/components/button.json, icon-button.json, glass-button.json. Android follows iOS: one EqualButton to the
// iOS spec (iOS: PrimaryButtonStyle(size:) · EqualButton(variant:size:)). This mirrors Messages' EqualButton(text,
// variant, size, fullWidth, loading, leadingIcon, trailingIcon, action) shape, with `kind` naming the DS variant axis.
package `in`.equal.ds.kit

import `in`.equal.ds.EqualBrand
import `in`.equal.ds.EqualTheme
import androidx.compose.animation.core.animateFloatAsState
import androidx.compose.animation.core.tween
import androidx.compose.foundation.BorderStroke
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.interaction.MutableInteractionSource
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.automirrored.filled.ArrowForward
import androidx.compose.material.icons.filled.Add
import androidx.compose.material.icons.filled.Close
import androidx.compose.material.icons.filled.MoreVert
import androidx.compose.material3.CircularProgressIndicator
import androidx.compose.material3.Icon
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.remember
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.alpha
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.graphicsLayer
import androidx.compose.ui.graphics.vector.ImageVector
import androidx.compose.ui.semantics.Role
import androidx.compose.ui.semantics.contentDescription
import androidx.compose.ui.semantics.selected
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.semantics.stateDescription
import androidx.compose.ui.text.TextStyle
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.tooling.preview.PreviewParameter
import androidx.compose.ui.tooling.preview.PreviewParameterProvider
import androidx.compose.ui.unit.Dp
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp

// ── Button ───────────────────────────────────────────────────────────────────────────────────────────────────

/**
 * Kind axis, picked by the action's job (D22): Primary, the main action (one per surface); Outline, only the middle of
 * three; Tonal, an action on one row or card; Text, the way out; Destructive, only for what can't be undone, with a
 * Text Cancel. Two actions are always Primary + Text, never Outline. Never two filled buttons in one stack.
 */
enum class EqualButtonKind { Primary, Outline, Tonal, Text, Destructive }

/** Size axis, by place (D22): Small · 44 fit (rows, cards), Regular · 48 fit (in content), Large · 56 full width (bottom of a screen, sheets). */
enum class EqualButtonSize { Small, Regular, Large }

/** State axis, for previews and for screens that drive the state themselves. */
enum class EqualButtonState { Default, Pressed, Disabled, Loading }

private data class ButtonColors(val container: Color, val content: Color, val edge: Color?)

@Composable
private fun buttonColors(kind: EqualButtonKind, enabled: Boolean): ButtonColors {
    val c = EqualTheme.colors
    if (!enabled) {
        // Disabled: button/disabled with text/on-action-disabled. Text keeps no container.
        return if (kind == EqualButtonKind.Text) ButtonColors(Color.Transparent, c.textActionDisabled, null)
        else ButtonColors(c.buttonDisabled, c.textOnActionDisabled, null)
    }
    return when (kind) {
        EqualButtonKind.Primary -> ButtonColors(c.buttonPrimary, c.textOnAction, null)
        // Tonal (D22): Equal AI the 8% action wash, Messages the neutral fill, from the component tokens.
        EqualButtonKind.Tonal -> ButtonColors(c.componentButtonTonal, c.componentButtonOnTonal, null)
        // A control on the page, a card or a sheet: color.bg.raised, always with its color.stroke.medium edge (D21).
        EqualButtonKind.Outline -> ButtonColors(c.bgRaised, c.textPrimary, c.strokeMedium)
        EqualButtonKind.Text -> ButtonColors(Color.Transparent, c.textPrimary, null)
        EqualButtonKind.Destructive -> ButtonColors(c.buttonDanger, c.textOnDanger, null)
    }
}

@Composable
private fun buttonHeight(size: EqualButtonSize): Dp = when (size) {
    EqualButtonSize.Small -> EqualTheme.dimens.sizeControlHeightMedium
    EqualButtonSize.Regular -> EqualTheme.dimens.sizeControlHeightRegular
    EqualButtonSize.Large -> EqualTheme.dimens.sizeControlHeightLarge
}

@Composable
private fun buttonPaddingH(size: EqualButtonSize): Dp = when (size) {
    EqualButtonSize.Small -> EqualTheme.dimens.brandComponentButtonPaddingHSmall
    EqualButtonSize.Regular -> EqualTheme.dimens.brandComponentButtonPaddingHRegular
    EqualButtonSize.Large -> EqualTheme.dimens.brandComponentButtonPaddingHLarge
}

/**
 * Labels use Android's Material-mapped type (translation.md §9), not the iOS scale: Small takes text.role.button
 * (LabelLarge 14/20 SemiBold); Regular takes text.role.button at the component's own label size
 * (brand.component.button.label-size-regular) and brand weight; Large takes text.scale-android.bodyLarge (16/24, the
 * Android step for iOS Body) at the brand's large weight.
 */
@Composable
private fun buttonLabelStyle(size: EqualButtonSize): TextStyle = when (size) {
    EqualButtonSize.Small -> EqualTheme.text.roleButton
    EqualButtonSize.Regular -> EqualTheme.text.roleButton.copy(
        fontSize = EqualTheme.dimens.brandComponentButtonLabelSizeRegular.value.sp,
        fontWeight = KitBrand.buttonLabelWeightRegular,
    )
    EqualButtonSize.Large -> EqualTheme.text.scaleAndroidBodyLarge.copy(fontWeight = KitBrand.buttonLabelWeightLarge)
}

// DS component: Button
/**
 * The Equal button. Pressed: Equal AI dims to brand.component.button.pressed-opacity (0.8) and scales to .95;
 * Messages lays the pressed overlay (brand.component.button.pressed-overlay) and scales to .97.
 * Loading: Equal AI shows a spinner before the label (gap spacing.scale.small); Messages' spinner replaces the label.
 * Every size keeps a 44 dp touch area.
 */
@Composable
fun EqualButton(
    text: String,
    onClick: () -> Unit,
    modifier: Modifier = Modifier,
    kind: EqualButtonKind = EqualButtonKind.Primary,
    size: EqualButtonSize = EqualButtonSize.Regular,
    fullWidth: Boolean = false,
    enabled: Boolean = true,
    loading: Boolean = false,
    leadingIcon: ImageVector? = null,
    trailingIcon: ImageVector? = null,
    forcePressed: Boolean = false,
) {
    val d = EqualTheme.dimens
    val v = EqualTheme.values
    val brand = LocalKitBrand.current
    val reduceMotion = rememberReduceMotion()
    val interaction = remember { MutableInteractionSource() }
    val down = rememberPressed(interaction, forcePressed) && enabled && !loading
    val colors = buttonColors(kind, enabled)
    val shape = capsule()
    val pressedScale = if (brand == EqualBrand.EqualAi) 0.95f else 0.97f // DS: no token (pressed scale .95 / .97)
    val scale by animateFloatAsState(
        targetValue = if (down && !reduceMotion) pressedScale else 1f,
        animationSpec = tween(EqualTheme.motion.durationQuick),
        label = "buttonScale",
    )
    val showsLabelWhileLoading = KitBrand.buttonLoadingShowsLabel
    val loadingLabel = EqualKitStrings.COMMON_LOADING

    Box(
        modifier = modifier
            .then(if (fullWidth) Modifier.fillMaxWidth() else Modifier)
            .minTapTarget()
            .clickable(
                interactionSource = interaction,
                indication = null,
                enabled = enabled && !loading,
                role = Role.Button,
                onClick = onClick,
            )
            .semantics { if (loading) stateDescription = loadingLabel },
        contentAlignment = Alignment.Center,
    ) {
        Box(
            modifier = Modifier
                .graphicsLayer {
                    scaleX = scale
                    scaleY = scale
                    alpha = if (down) v.brandComponentButtonPressedOpacity else 1f
                }
                .then(if (fullWidth) Modifier.fillMaxWidth() else Modifier)
                .height(buttonHeight(size))
                .clip(shape)
                .background(colors.container, shape)
                .then(if (colors.edge != null) Modifier.border(BorderStroke(d.strokeBorder, colors.edge), shape) else Modifier)
                .then(
                    if (down && v.brandComponentButtonPressedOverlay > 0f) {
                        Modifier.background(EqualTheme.colors.fillSubtle.copy(alpha = EqualTheme.colors.fillSubtle.alpha * v.brandComponentButtonPressedOverlay))
                    } else Modifier,
                )
                .padding(horizontal = buttonPaddingH(size)),
            contentAlignment = Alignment.Center,
        ) {
            Row(
                horizontalArrangement = Arrangement.spacedBy(d.spacingScaleSmall),
                verticalAlignment = Alignment.CenterVertically,
                modifier = Modifier.alpha(if (loading && !showsLabelWhileLoading) 0f else 1f),
            ) {
                if (loading && showsLabelWhileLoading) {
                    CircularProgressIndicator(
                        modifier = Modifier.size(d.sizeIconMedium),
                        color = colors.content,
                        strokeWidth = d.strokeThick,
                    )
                } else if (leadingIcon != null) {
                    Icon(leadingIcon, contentDescription = null, tint = colors.content, modifier = Modifier.size(d.sizeIconMedium))
                }
                Text(
                    text = text,
                    style = buttonLabelStyle(size),
                    color = colors.content,
                    maxLines = 1,
                    overflow = TextOverflow.Ellipsis,
                )
                if (trailingIcon != null && !loading) {
                    Icon(trailingIcon, contentDescription = null, tint = colors.content, modifier = Modifier.size(d.sizeIconMedium))
                }
            }
            if (loading && !showsLabelWhileLoading) {
                EqualSpinner(color = colors.content)
            }
        }
    }
}

/** Convenience: drive the button from the DS State axis. */
@Composable
fun EqualButton(
    text: String,
    state: EqualButtonState,
    onClick: () -> Unit,
    modifier: Modifier = Modifier,
    kind: EqualButtonKind = EqualButtonKind.Primary,
    size: EqualButtonSize = EqualButtonSize.Regular,
    fullWidth: Boolean = false,
    leadingIcon: ImageVector? = null,
    trailingIcon: ImageVector? = null,
) = EqualButton(
    text = text,
    onClick = onClick,
    modifier = modifier,
    kind = kind,
    size = size,
    fullWidth = fullWidth,
    enabled = state != EqualButtonState.Disabled,
    loading = state == EqualButtonState.Loading,
    leadingIcon = leadingIcon,
    trailingIcon = trailingIcon,
    forcePressed = state == EqualButtonState.Pressed,
)

// ── Icon button ──────────────────────────────────────────────────────────────────────────────────────────────

/** Control (Equal AI DSCircularIconButton neutral), Tonal, Secondary, Text (Messages EqualIconButton). */
enum class EqualIconButtonKind { Control, Tonal, Secondary, Text }

/** 28 (Equal AI), 32, 44, 48. */
enum class EqualIconButtonSize { S28, S32, S44, S48 }

enum class EqualIconButtonState { Default, Pressed, Selected, Disabled }

@Composable
private fun iconButtonDiameter(size: EqualIconButtonSize): Dp = when (size) {
    EqualIconButtonSize.S28 -> 28.dp // DS: no token (Control 28, InstructionPresetCardView)
    EqualIconButtonSize.S32 -> EqualTheme.dimens.sizeControlHeightSmall
    EqualIconButtonSize.S44 -> EqualTheme.dimens.sizeControlHeightMedium
    EqualIconButtonSize.S48 -> EqualTheme.dimens.sizeControlHeightRegular
}

@Composable
private fun iconButtonGlyph(size: EqualIconButtonSize): Dp = when (size) {
    EqualIconButtonSize.S28 -> EqualTheme.dimens.sizeIconSmall
    EqualIconButtonSize.S32 -> EqualTheme.dimens.sizeIconMedium
    EqualIconButtonSize.S44, EqualIconButtonSize.S48 -> EqualTheme.dimens.sizeIconLarge
}

// DS component: Icon button
/**
 * Circular icon button. Selected puts bg/fill behind Secondary and Text. Android: Material IconButton with these fills.
 * Control is Equal AI's round control button (fill/control); Secondary is bg/raised with a stroke/medium edge.
 */
@Composable
fun EqualIconButton(
    icon: ImageVector,
    contentDescription: String,
    onClick: () -> Unit,
    modifier: Modifier = Modifier,
    kind: EqualIconButtonKind = EqualIconButtonKind.Tonal,
    size: EqualIconButtonSize = EqualIconButtonSize.S44,
    selected: Boolean = false,
    enabled: Boolean = true,
    forcePressed: Boolean = false,
) {
    val c = EqualTheme.colors
    val d = EqualTheme.dimens
    val v = EqualTheme.values
    val interaction = remember { MutableInteractionSource() }
    val down = rememberPressed(interaction, forcePressed) && enabled
    val (fill, glyph) = when (kind) {
        // A glyph takes a text token (D21): text/action, never the button/primary fill.
        EqualIconButtonKind.Control -> c.fillControl to c.textAction
        EqualIconButtonKind.Tonal -> c.bgFill to c.textPrimary
        // Secondary sits on the page, a card or a sheet: bg/raised with its stroke/medium edge (D21).
        EqualIconButtonKind.Secondary -> (if (selected) c.bgFill else c.bgRaised) to c.textPrimary
        EqualIconButtonKind.Text -> (if (selected) c.bgFill else Color.Transparent) to c.textPrimary
    }
    val edge = if (kind == EqualIconButtonKind.Secondary && !selected) c.strokeMedium else null
    val selectedLabel = EqualKitStrings.COMMON_SELECTED

    Box(
        modifier = modifier
            .minTapTarget()
            .clickable(interactionSource = interaction, indication = null, enabled = enabled, role = Role.Button, onClick = onClick)
            .semantics {
                this.contentDescription = contentDescription
                this.selected = selected
                if (selected) stateDescription = selectedLabel
            },
        contentAlignment = Alignment.Center,
    ) {
        Box(
            modifier = Modifier
                .size(iconButtonDiameter(size))
                .alpha(if (!enabled) v.opacityDisabled else if (down) v.brandComponentButtonPressedOpacity else 1f)
                .clip(CircleShape)
                .background(fill, CircleShape)
                .then(if (edge != null) Modifier.border(d.strokeBorder, edge, CircleShape) else Modifier)
                .then(if (down && v.brandComponentButtonPressedOverlay > 0f) Modifier.background(c.fillSubtle) else Modifier),
            contentAlignment = Alignment.Center,
        ) {
            Icon(icon, contentDescription = null, tint = glyph, modifier = Modifier.size(iconButtonGlyph(size)))
        }
    }
}

// ── Glass button ─────────────────────────────────────────────────────────────────────────────────────────────

/** 42 and 48 (Equal AI DSGlassButtonStyle), 44 (Messages eqGlass). */
enum class EqualGlassButtonSize { S42, S48, S44 }

// DS component: Glass button
/**
 * Circular glass control over content. Android: a Material IconButton on a translucent bg/glass circle with a
 * hairline stroke/medium edge and elevation.level1. Pressed: scale 0.95 (the iOS material fallback), opacity 0.7.
 * Hit area 44. Glyph: Equal AI 18 in text/secondary (it was text/primary at 80%; text is never faded, D21),
 * Messages 24 in text/primary.
 */
@Composable
fun EqualGlassButton(
    icon: ImageVector,
    contentDescription: String,
    onClick: () -> Unit,
    modifier: Modifier = Modifier,
    size: EqualGlassButtonSize = EqualGlassButtonSize.S42,
    forcePressed: Boolean = false,
) {
    val c = EqualTheme.colors
    val d = EqualTheme.dimens
    val reduceMotion = rememberReduceMotion()
    val interaction = remember { MutableInteractionSource() }
    val down = rememberPressed(interaction, forcePressed)
    val diameter = when (size) {
        EqualGlassButtonSize.S42 -> 42.dp // DS: no token (Glass button 42)
        EqualGlassButtonSize.S48 -> d.sizeControlHeightRegular
        EqualGlassButtonSize.S44 -> d.sizeControlHeightMedium
    }
    val isMessages = size == EqualGlassButtonSize.S44
    val glyphSize = if (isMessages) d.sizeIconLarge else 18.dp // DS: no token (glass glyph 18 semibold)
    val glyphColor = c.textPrimary // solid, as in the SwiftUI and React kits: never a faded text token (D21)

    Box(
        modifier = modifier
            .minTapTarget()
            .clickable(interactionSource = interaction, indication = null, role = Role.Button, onClick = onClick)
            .semantics { this.contentDescription = contentDescription },
        contentAlignment = Alignment.Center,
    ) {
        Box(
            modifier = Modifier
                .graphicsLayer {
                    val s = if (down && !reduceMotion) 0.95f else 1f // DS: no token (glass pressed scale)
                    scaleX = s
                    scaleY = s
                    alpha = if (down) 0.7f else 1f // DS: no token (glass pressed opacity 0.7)
                }
                .size(diameter)
                .equalShadow(EqualElevation.Level1, CircleShape)
                .clip(CircleShape)
                .background(c.bgGlass, CircleShape)
                .border(d.strokeHairline, c.strokeMedium, CircleShape),
            contentAlignment = Alignment.Center,
        ) {
            Icon(icon, contentDescription = null, tint = glyphColor, modifier = Modifier.size(glyphSize))
        }
    }
}

// ── Previews ─────────────────────────────────────────────────────────────────────────────────────────────────

class ButtonStateProvider : PreviewParameterProvider<EqualButtonState> {
    override val values = EqualButtonState.entries.asSequence()
}

class IconButtonStateProvider : PreviewParameterProvider<EqualIconButtonState> {
    override val values = EqualIconButtonState.entries.asSequence()
}

/** Every kind and size in one state, Equal AI. */
@KitPreviews
@Composable
private fun ButtonEqualAiPreview(@PreviewParameter(ButtonStateProvider::class) state: EqualButtonState) {
    KitPreviewSurface(EqualBrand.EqualAi) { ButtonMatrix(state) }
}

/** Every kind and size in one state, Messages. */
@KitPreviews
@Composable
private fun ButtonMessagesPreview(@PreviewParameter(ButtonStateProvider::class) state: EqualButtonState) {
    KitPreviewSurface(EqualBrand.Messages) { ButtonMatrix(state) }
}

@Composable
private fun ButtonMatrix(state: EqualButtonState) {
    Column(verticalArrangement = Arrangement.spacedBy(EqualTheme.dimens.spacingScaleSmall)) {
        EqualButtonSize.entries.forEach { size ->
            EqualButtonKind.entries.forEach { kind ->
                EqualButton("Continue", state, onClick = {}, kind = kind, size = size)
            }
        }
        EqualButton("Continue", state, onClick = {}, fullWidth = true, size = EqualButtonSize.Large, trailingIcon = Icons.AutoMirrored.Filled.ArrowForward)
    }
}

@KitPreviews
@Composable
private fun IconButtonPreview(@PreviewParameter(IconButtonStateProvider::class) state: EqualIconButtonState) {
    KitPreviewSurface {
        Column(verticalArrangement = Arrangement.spacedBy(EqualTheme.dimens.spacingScaleSmall)) {
            EqualIconButtonKind.entries.forEach { kind ->
                Row(horizontalArrangement = Arrangement.spacedBy(EqualTheme.dimens.spacingScaleSmall)) {
                    EqualIconButtonSize.entries.forEach { size ->
                        EqualIconButton(
                            icon = Icons.Filled.Add,
                            contentDescription = "Add",
                            onClick = {},
                            kind = kind,
                            size = size,
                            selected = state == EqualIconButtonState.Selected,
                            enabled = state != EqualIconButtonState.Disabled,
                            forcePressed = state == EqualIconButtonState.Pressed,
                        )
                    }
                }
            }
        }
    }
}

class GlassPressedProvider : PreviewParameterProvider<Boolean> {
    override val values = sequenceOf(false, true)
}

@KitPreviews
@Composable
private fun GlassButtonPreview(@PreviewParameter(GlassPressedProvider::class) pressed: Boolean) {
    KitPreviewSurface {
        Row(horizontalArrangement = Arrangement.spacedBy(EqualTheme.dimens.spacingScaleSmall)) {
            EqualGlassButton(Icons.Filled.MoreVert, "More", onClick = {}, size = EqualGlassButtonSize.S42, forcePressed = pressed)
            EqualGlassButton(Icons.Filled.Close, "Close", onClick = {}, size = EqualGlassButtonSize.S48, forcePressed = pressed)
            EqualGlassButton(Icons.Filled.Close, "Close", onClick = {}, size = EqualGlassButtonSize.S44, forcePressed = pressed)
        }
    }
}

// Equal design system · component code for Jetpack Compose. This file lives in the design system repository at
// code/compose/Controls.kt. Change it there: every other copy (the equal-ds plugin keeps one) is synced from it.
// Starter code built on the generated tokens: every `EqualTheme.*` name is a token in dist/ (Android resources in
// dist/android/<style>/res). code/README.md says what else it needs. A `// DS component:` line names the component a
// composable is the code for; scripts/code_index.py reads those lines into code/index.json.
//
// Controls · Equal DS "Selection controls", "Inputs & composer" (fields), "Chips, badges & tags" and "Avatars".
// Spec: toggle.json, checkbox.json, radio.json, text-field.json, filter-chip.json, suggestion-chip.json, badge.json,
// tag.json, avatar.json. Android follows iOS: the same shapes and colours, Material Icons, DM Sans at Android sizes.
package `in`.equal.ds.kit

import `in`.equal.ds.EqualBrand
import `in`.equal.ds.EqualTheme
import androidx.compose.animation.core.animateDpAsState
import androidx.compose.animation.core.snap
import androidx.compose.animation.core.tween
import androidx.compose.foundation.Image
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.interaction.MutableInteractionSource
import androidx.compose.foundation.interaction.collectIsFocusedAsState
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.heightIn
import androidx.compose.foundation.layout.offset
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.sizeIn
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.selection.selectable
import androidx.compose.foundation.selection.toggleable
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.text.BasicTextField
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.AccountCircle
import androidx.compose.material.icons.filled.Check
import androidx.compose.material.icons.filled.Person
import androidx.compose.material.icons.filled.Search
import androidx.compose.material.icons.outlined.Notifications
import androidx.compose.material3.Icon
import androidx.compose.material3.Switch
import androidx.compose.material3.SwitchDefaults
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.alpha
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.Brush
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.SolidColor
import androidx.compose.ui.graphics.painter.Painter
import androidx.compose.ui.graphics.vector.ImageVector
import androidx.compose.ui.layout.ContentScale
import androidx.compose.ui.platform.LocalDensity
import androidx.compose.ui.semantics.Role
import androidx.compose.ui.semantics.clearAndSetSemantics
import androidx.compose.ui.semantics.contentDescription
import androidx.compose.ui.semantics.error
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.tooling.preview.PreviewParameter
import androidx.compose.ui.tooling.preview.PreviewParameterProvider
import androidx.compose.ui.unit.Dp
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp

// ── Toggle ───────────────────────────────────────────────────────────────────────────────────────────────────

/** DS toggle (Equal AI DSToggle), Settings toggle (Equal AI SettingsToggleStyle), Native (Messages EqualSwitch). */
enum class EqualToggleType { Ds, Settings, Native }

// DS component: Toggle
/**
 * DS toggle: 58 × 34, thumb 26 inset 4; the track is the same on and off; thumb button/primary on, toggle/thumb-off off;
 * no disabled styling. Settings toggle: 44 × 24, track button/primary on / toggle/track off, white 20 thumb inset 2,
 * 50% when disabled. Native: Material Switch tinted button/primary.
 */
@Composable
fun EqualToggle(
    checked: Boolean,
    onCheckedChange: (Boolean) -> Unit,
    contentDescription: String,
    modifier: Modifier = Modifier,
    type: EqualToggleType = EqualToggleType.Ds,
    enabled: Boolean = true,
    onGlyph: ImageVector? = null,
    offGlyph: ImageVector? = null,
) {
    val c = EqualTheme.colors
    val d = EqualTheme.dimens
    val reduceMotion = rememberReduceMotion()

    if (type == EqualToggleType.Native) {
        Switch(
            checked = checked,
            onCheckedChange = onCheckedChange,
            enabled = enabled,
            modifier = modifier.semantics { this.contentDescription = contentDescription },
            colors = SwitchDefaults.colors(
                checkedTrackColor = c.buttonPrimary,
                checkedThumbColor = c.brandWhite, // the white thumb the Settings toggle uses; never bg/surface off its role (D21)
                checkedBorderColor = c.textAction, // an action-coloured edge is text/action (D21)
                uncheckedTrackColor = c.componentToggleTrack,
                uncheckedThumbColor = c.componentToggleThumbOff,
                uncheckedBorderColor = c.componentToggleTrack,
            ),
        )
        return
    }

    val isDs = type == EqualToggleType.Ds
    val trackW = if (isDs) 58.dp else 44.dp // DS: no token (DS toggle 58, Settings toggle 44)
    val trackH = if (isDs) 34.dp else 24.dp // DS: no token (DS toggle 34, Settings toggle 24)
    val thumb = if (isDs) 26.dp else 20.dp // DS: no token (thumb 26 / 20)
    val inset = if (isDs) d.spacingScaleXs else d.spacingScaleXxs
    val track = when {
        isDs -> c.componentToggleTrack
        checked -> c.buttonPrimary
        else -> c.componentToggleTrack
    }
    val thumbColor = when {
        isDs && checked -> c.buttonPrimary
        isDs -> c.componentToggleThumbOff
        else -> c.brandWhite
    }
    val offset by animateDpAsState(
        targetValue = if (checked) trackW - thumb - inset else inset,
        animationSpec = if (reduceMotion) snap() else tween(EqualTheme.motion.durationFast),
        label = "toggleThumb",
    )
    val disabledAlpha = 0.5f // DS: no token (Settings toggle 50% when disabled)

    Box(
        modifier = modifier
            .minTapTarget()
            .toggleable(
                value = checked,
                enabled = enabled,
                role = Role.Switch,
                interactionSource = remember { MutableInteractionSource() },
                indication = null,
                onValueChange = onCheckedChange,
            )
            .semantics { this.contentDescription = contentDescription },
        contentAlignment = Alignment.Center,
    ) {
        Box(
            Modifier
                .size(trackW, trackH)
                .alpha(if (!enabled && !isDs) disabledAlpha else 1f)
                .clip(capsule())
                .background(track, capsule()),
        ) {
            Box(
                Modifier
                    .offset(x = offset)
                    .align(Alignment.CenterStart)
                    .size(thumb)
                    .equalShadow(EqualElevation.Thumb, CircleShape)
                    .background(thumbColor, CircleShape),
                contentAlignment = Alignment.Center,
            ) {
                val glyph = if (checked) onGlyph else offGlyph
                if (glyph != null) {
                    Icon(
                        glyph,
                        contentDescription = null,
                        tint = if (checked) c.componentToggleGlyphOn else c.componentToggleGlyphOff,
                        modifier = Modifier.size(d.sizeIconSmall),
                    )
                }
            }
        }
    }
}

// ── Checkbox ─────────────────────────────────────────────────────────────────────────────────────────────────

/** Square (Equal AI DSSelectionCheckbox) and Square ink (Messages+revamp). */
enum class EqualCheckboxStyle { Square, SquareInk }

// DS component: Checkbox
/**
 * Square: 18 default (ships 20 and 24 too), radius 4, stroke 2 in selection/edge; checked fills button/primary with a
 * check at 0.55 of the size. Square ink: 20, radius 4, stroke 1.5 selection/edge; checked is an ink fill, bg/inverse
 * with a 16 check in text/on-inverse (D21).
 */
@Composable
fun EqualCheckbox(
    checked: Boolean,
    onCheckedChange: (Boolean) -> Unit,
    contentDescription: String,
    modifier: Modifier = Modifier,
    style: EqualCheckboxStyle = EqualCheckboxStyle.Square,
    size: Dp = if (style == EqualCheckboxStyle.Square) 18.dp else 20.dp, // DS: no token (checkbox 18 / 20)
) {
    val c = EqualTheme.colors
    val d = EqualTheme.dimens
    val shape = RoundedCornerShape(d.radiusScaleXs)
    val ink = style == EqualCheckboxStyle.SquareInk
    val fill = when {
        !checked -> Color.Transparent
        ink -> c.bgInverse
        else -> c.buttonPrimary
    }
    val edge = c.componentSelectionEdge // the unchecked ring, both brands (D21)
    val edgeWidth = if (ink) d.strokeMedium else d.strokeThick
    val checkSize = if (ink) d.sizeIconSmall else size * 0.55f // DS ratio: check at 0.55 of the box
    val checkColor = if (ink) c.textOnInverse else c.textOnAction

    Box(
        modifier = modifier
            .minTapTarget()
            .toggleable(
                value = checked,
                role = Role.Checkbox,
                interactionSource = remember { MutableInteractionSource() },
                indication = null,
                onValueChange = onCheckedChange,
            )
            .semantics { this.contentDescription = contentDescription },
        contentAlignment = Alignment.Center,
    ) {
        Box(
            Modifier
                .size(size)
                .clip(shape)
                .background(fill, shape)
                .then(if (!checked) Modifier.border(edgeWidth, edge, shape) else Modifier),
            contentAlignment = Alignment.Center,
        ) {
            if (checked) Icon(Icons.Filled.Check, contentDescription = null, tint = checkColor, modifier = Modifier.size(checkSize))
        }
    }
}

// ── Radio ────────────────────────────────────────────────────────────────────────────────────────────────────

// DS component: Radio
/**
 * Radio (Messages EqualRadio): 20, ring 2 (selection/edge off, text/primary on), dot 10 bg/inverse (an ink fill, D21).
 * Equal AI has no DS radio; adopt this one tinted ([brandTint] = true): ring text/action, dot button/primary.
 */
@Composable
fun EqualRadio(
    selected: Boolean,
    onClick: () -> Unit,
    contentDescription: String,
    modifier: Modifier = Modifier,
    brandTint: Boolean = LocalKitBrand.current == EqualBrand.EqualAi,
) {
    val c = EqualTheme.colors
    val d = EqualTheme.dimens
    val onRing = if (brandTint) c.textAction else c.textPrimary // an edge takes a text token, never a fill
    val onDot = if (brandTint) c.buttonPrimary else c.bgInverse // the dot is an area: a fill token
    Box(
        modifier = modifier
            .minTapTarget()
            .selectable(
                selected = selected,
                role = Role.RadioButton,
                interactionSource = remember { MutableInteractionSource() },
                indication = null,
                onClick = onClick,
            )
            .semantics { this.contentDescription = contentDescription },
        contentAlignment = Alignment.Center,
    ) {
        Box(
            Modifier
                .size(20.dp) // DS: no token (radio 20)
                .border(d.strokeThick, if (selected) onRing else c.componentSelectionEdge, CircleShape),
            contentAlignment = Alignment.Center,
        ) {
            if (selected) Box(Modifier.size(10.dp).background(onDot, CircleShape)) // DS: no token (radio dot 10)
        }
    }
}

// ── Text field ───────────────────────────────────────────────────────────────────────────────────────────────

/** Pill field (Equal AI PillField), Field and Search (Messages EqualTextField), Address field (Equal AI AddressFormField). */
enum class EqualTextFieldType { Pill, Field, Search, Address }

enum class EqualTextFieldState { Default, Filled, Focused, Error }

// DS component: Text field
/**
 * Every type is the field contract (D23): a capsule 48 high (size.layout.field-height) with a stroke/medium
 * edge (D21), input roleInput, helper and error roleHelper, 8 below. It grows with larger text, never shrinks. A field
 * with a fill is bg/raised (Field, Search, Address). Pill: no fill (transparent), 20 at the sides, helper centred. Pill and Address focus text/action 1.5; Field and Search focus text/primary (Messages'
 * own look); Search has a 20 magnifier. Android follows iOS: these capsules replace the stock OutlinedTextField.
 */
@Composable
fun EqualTextField(
    value: String,
    onValueChange: (String) -> Unit,
    label: String,
    modifier: Modifier = Modifier,
    type: EqualTextFieldType = EqualTextFieldType.Pill,
    placeholder: String = "",
    helper: String? = null,
    isError: Boolean = false,
    leadingIcon: ImageVector? = null,
    forceFocused: Boolean = false,
) {
    val c = EqualTheme.colors
    val d = EqualTheme.dimens
    val interaction = remember { MutableInteractionSource() }
    val focused = interaction.collectIsFocusedAsState().value || forceFocused
    val shape = capsule()
    val fill = if (type == EqualTextFieldType.Pill) Color.Transparent else c.bgRaised // Pill has no fill; a field with a fill is bg/raised (D21)
    val messages = type == EqualTextFieldType.Field || type == EqualTextFieldType.Search
    val (edgeColor, edgeWidth) = when {
        isError -> c.feedbackError to d.strokeMedium
        focused && messages -> c.textPrimary to d.strokeThin
        focused -> c.textAction to d.strokeMedium
        else -> c.strokeMedium to d.strokeThin
    }
    val textStyle = EqualTheme.text.roleInput
    val icon = leadingIcon ?: if (type == EqualTextFieldType.Search) Icons.Filled.Search else null
    val errorText = helper ?: label

    Column(modifier, verticalArrangement = Arrangement.spacedBy(d.spacingLayoutTitleGap)) {
        BasicTextField(
            value = value,
            onValueChange = onValueChange,
            textStyle = textStyle.copy(color = c.textPrimary),
            cursorBrush = SolidColor(c.textAction),
            singleLine = true,
            interactionSource = interaction,
            modifier = Modifier
                .fillMaxWidth()
                .minTapHeight()
                .semantics {
                    contentDescription = label
                    if (isError) error(errorText)
                },
            decorationBox = { inner ->
                Row(
                    modifier = Modifier
                        .fillMaxWidth()
                        .heightIn(min = d.sizeLayoutFieldHeight)
                        .clip(shape)
                        .background(fill, shape)
                        .border(edgeWidth, edgeColor, shape)
                        .padding(
                            horizontal = if (type == EqualTextFieldType.Pill) d.spacingScaleComfortable else d.spacingScaleMedium,
                            vertical = d.spacingScaleCompact, // only bites when larger text needs the room
                        ),
                    verticalAlignment = Alignment.CenterVertically,
                    horizontalArrangement = Arrangement.spacedBy(d.spacingScaleSmall),
                ) {
                    if (icon != null) Icon(icon, contentDescription = null, tint = c.textSecondary, modifier = Modifier.size(d.sizeIconMedium))
                    Box(Modifier.weight(1f)) {
                        if (value.isEmpty()) Text(placeholder, style = textStyle, color = c.textPlaceholder, maxLines = 1)
                        inner()
                    }
                }
            },
        )
        if (helper != null) {
            Text(
                helper,
                style = EqualTheme.text.roleHelper,
                color = if (isError) c.feedbackError else c.textSecondary,
                textAlign = if (type == EqualTextFieldType.Pill) TextAlign.Center else TextAlign.Start,
                modifier = Modifier.fillMaxWidth(),
            )
        }
    }
}

// ── Chips ────────────────────────────────────────────────────────────────────────────────────────────────────

// DS component: Filter chip
/**
 * Filter chip (Messages · NEW): 36 high (size.layout.pill-height), 16 side padding, capsule, icon 20 with a 6 gap (D23).
 * Unselected: clear (transparent) with a stroke/medium edge. Selected: bg/fill, no edge (never ink-filled). The label is roleChip in
 * both, so selecting never changes the width. Row: 8 apart, 16 from the edge.
 */
@Composable
fun FilterChip(
    label: String,
    selected: Boolean,
    onClick: () -> Unit,
    modifier: Modifier = Modifier,
    icon: ImageVector? = null,
    forcePressed: Boolean = false,
) {
    val c = EqualTheme.colors
    val d = EqualTheme.dimens
    val interaction = remember { MutableInteractionSource() }
    val down = rememberPressed(interaction, forcePressed)
    val shape = capsule()
    Box(
        modifier = modifier
            .minTapHeight()
            .selectable(selected = selected, role = Role.Tab, interactionSource = interaction, indication = null, onClick = onClick),
        contentAlignment = Alignment.Center,
    ) {
        Row(
            Modifier
                .height(d.sizeLayoutPillHeight) // the chip contract (D23): 36 high, 16 sides
                .clip(shape)
                .background(if (selected) c.bgFill else Color.Transparent, shape)
                .then(if (!selected) Modifier.border(d.strokeThin, c.strokeMedium, shape) else Modifier)
                .then(if (down) Modifier.background(c.fillSubtle) else Modifier)
                .padding(horizontal = d.spacingLayoutPillPadding),
            verticalAlignment = Alignment.CenterVertically,
            horizontalArrangement = Arrangement.spacedBy(d.spacingOptical6),
        ) {
            if (icon != null) Icon(icon, contentDescription = null, tint = c.textPrimary, modifier = Modifier.size(d.sizeIconMedium))
            Text(
                label,
                style = EqualTheme.text.roleChip,
                color = c.textPrimary,
                maxLines = 1,
            )
        }
    }
}

/** Messages has all four. Equal AI has Neutral (read) and Suggested (unread); Highlight and Commit draw as Suggested there. */
enum class ActionChipStyle { Neutral, Suggested, Highlight, Commit }

// DS component: Action chip; Suggestion chip
/**
 * Action chip (D25): the next step Equal offers, one tap. One component, two app styles, picked from the brand. Both: 44
 * high, capsule, 8 to the label, roleChip, one line. An AI action, so it leads with an emoji, not an icon (D17): untinted,
 * the same on iOS, skipped by TalkBack.
 * Equal AI: raised (stroke 1.5, elevation.level1), 20 at the sides, text/primary labels.
 * Messages: flat (stroke 1), 16 at the sides; Commit is the action green, one per row.
 */
@Composable
fun ActionChip(
    label: String,
    onClick: () -> Unit,
    modifier: Modifier = Modifier,
    style: ActionChipStyle = ActionChipStyle.Neutral,
    emoji: String? = null,
) {
    val c = EqualTheme.colors
    val d = EqualTheme.dimens
    val shape = capsule()
    val raised = LocalKitBrand.current == EqualBrand.EqualAi
    val (fill, ink, edge) = when {
        raised -> Triple(if (style == ActionChipStyle.Neutral) c.bgRaised else c.fillBrandTint, c.textPrimary, c.strokeMedium)
        style == ActionChipStyle.Suggested -> Triple(c.fillBrandTint, c.textAction, c.actionStrokeUnread)
        style == ActionChipStyle.Highlight -> Triple(c.bgRaised, c.textAction, c.textAction) // an action-coloured edge is text/action
        style == ActionChipStyle.Commit -> Triple(c.buttonPrimary, c.textOnAction, null)
        else -> Triple(c.bgRaised, c.textPrimary, c.strokeMedium)
    }
    Row(
        modifier = modifier
            .height(d.sizeControlHeightMedium)
            .then(if (raised) Modifier.equalShadow(EqualElevation.Level1, shape) else Modifier)
            .clip(shape)
            .background(fill, shape)
            .then(if (edge != null) Modifier.border(if (raised) d.strokeMedium else d.strokeThin, edge, shape) else Modifier)
            .clickable(role = Role.Button, onClick = onClick)
            .padding(horizontal = if (raised) d.spacingScaleComfortable else d.spacingScaleMedium),
        verticalAlignment = Alignment.CenterVertically,
        horizontalArrangement = Arrangement.spacedBy(d.spacingScaleSmall),
    ) {
        if (emoji != null) {
            val slot = if (raised) 18.dp else d.sizeIconSmall // DS: no token (18 slot on Equal AI)
            Box(Modifier.size(slot).clearAndSetSemantics {}, contentAlignment = Alignment.Center) {
                Text(emoji, fontSize = if (raised) 14.sp else 13.sp, lineHeight = 16.sp, maxLines = 1, softWrap = false) // DS: no token (emoji 14 in 18, 13 in 16)
            }
        }
        Text(label, style = EqualTheme.text.roleChip, color = ink, maxLines = 1)
    }
}

// DS component: Suggestion chip
/** Retired by D25: the same chip under its old Messages name. */
@Deprecated("Use ActionChip (D25)", ReplaceWith("ActionChip(label, onClick, modifier, style, emoji)"))
@Composable
fun SuggestionChip(
    label: String,
    onClick: () -> Unit,
    modifier: Modifier = Modifier,
    style: ActionChipStyle = ActionChipStyle.Neutral,
    emoji: String? = null,
) = ActionChip(label, onClick, modifier, style, emoji)

@Deprecated("Use ActionChipStyle (D25)", ReplaceWith("ActionChipStyle"))
typealias SuggestionChipStyle = ActionChipStyle

// ── Badge ────────────────────────────────────────────────────────────────────────────────────────────────────

enum class EqualBadgeType { Count, Dot, Label }

enum class EqualBadgeTone { Action, Danger, Neutral }

// DS component: Badge
/**
 * Badge (Messages extension; Equal AI has none). Count: micro SemiBold, min 20, 6 padding, badge/action-fill +
 * badge/action-label (Danger: button/danger + text/on-danger). Dot: 12. Label: the tag shape (D23) with a 0.5 hairline
 * outline, micro in text/secondary (tone never changes it).
 */
@Composable
fun EqualBadge(
    modifier: Modifier = Modifier,
    type: EqualBadgeType = EqualBadgeType.Count,
    tone: EqualBadgeTone = EqualBadgeTone.Action,
    text: String = "",
    contentDescription: String? = null,
) {
    val c = EqualTheme.colors
    val d = EqualTheme.dimens
    val (fill, ink) = if (tone == EqualBadgeTone.Danger) c.buttonDanger to c.textOnDanger else c.componentBadgeActionFill to c.componentBadgeActionLabel
    val a11y = Modifier.semantics { if (contentDescription != null) this.contentDescription = contentDescription }
    when (type) {
        EqualBadgeType.Count -> Box(
            modifier
                .then(a11y)
                .sizeIn(minWidth = 20.dp, minHeight = 20.dp) // DS: no token (badge min 20)
                .background(fill, capsule())
                .padding(horizontal = d.spacingOptical6),
            contentAlignment = Alignment.Center,
        ) { Text(text, style = EqualTheme.text.roleMicro.copy(fontWeight = FontWeight.SemiBold), color = ink) }
        EqualBadgeType.Dot -> Box(modifier.then(a11y).size(12.dp).background(fill, CircleShape)) // DS: no token (dot 12)
        EqualBadgeType.Label -> Box(
            modifier
                .then(a11y)
                .border(d.strokeHairline, c.strokeMedium, tagShape())
                .tagBox(),
            contentAlignment = Alignment.Center,
        ) { Text(text, style = EqualTheme.text.roleMicro, color = c.textSecondary) }
    }
}

// ── Tag ──────────────────────────────────────────────────────────────────────────────────────────────────────

enum class EqualTagType { Outline, New }

/** The one tag shape (D23), shared by Tag and Badge · Label: 20 high, 6 at the sides, radius 8. */
@Composable
private fun tagShape() = RoundedCornerShape(EqualTheme.dimens.radiusLayoutTag)

@Composable
private fun Modifier.tagBox(): Modifier =
    heightIn(min = EqualTheme.dimens.sizeLayoutTagHeight).padding(horizontal = EqualTheme.dimens.spacingOptical6)

// DS component: Tag
/**
 * Tag (Equal AI core). One shape, micro label; only the colour differs. Outline (DSOutlineTag): text/secondary with a
 * stroke/strong 1 edge. New: text/on-action on the green gradient, left to right #29C75C → #008D38 (raw feature art;
 * gradients are not tokens).
 */
@Composable
fun EqualTag(text: String, modifier: Modifier = Modifier, type: EqualTagType = EqualTagType.Outline) {
    val c = EqualTheme.colors
    val d = EqualTheme.dimens
    when (type) {
        EqualTagType.Outline -> Box(
            modifier
                .border(d.strokeThin, c.strokeStrong, tagShape())
                .tagBox(),
            contentAlignment = Alignment.Center,
        ) { Text(text, style = EqualTheme.text.roleMicro, color = c.textSecondary) }
        EqualTagType.New -> Box(
            modifier
                .clip(tagShape())
                .background(Brush.horizontalGradient(listOf(Color(0xFF29C75C), Color(0xFF008D38)))) // DS: no token (Tag · New, feature art)
                .tagBox(),
            contentAlignment = Alignment.Center,
        ) {
            // Label: text/on-action on the green art.
            Text(text, style = EqualTheme.text.roleMicro, color = c.textOnAction)
        }
    }
}

// ── Avatar ───────────────────────────────────────────────────────────────────────────────────────────────────

enum class EqualAvatarTone { Green, Blue, Purple, Orange, Teal, Pink, None }

/**
 * Tone from the name, never by hand. Cycle: green, blue, purple, orange, teal, pink. The hash is the sum of the
 * name's UTF-16 code units mod 6, so iOS, Android and the web pick the same tone.
 */
fun avatarToneFor(name: String): EqualAvatarTone {
    val cycle = listOf(EqualAvatarTone.Green, EqualAvatarTone.Blue, EqualAvatarTone.Purple, EqualAvatarTone.Orange, EqualAvatarTone.Teal, EqualAvatarTone.Pink)
    return cycle[name.sumOf { it.code } % cycle.size]
}

/** One or two letters from a name. Letters only: a phone number or an emoji gives none (the avatar draws the person placeholder). */
fun initialsFor(name: String): String =
    name.trim().split(Regex("\\s+")).filter { it.isNotEmpty() && it.first().isLetter() }.take(2).joinToString("") { it.first().uppercase() }

// DS component: Avatar
/**
 * Avatar (Messages EqualAvatar; Equal AI Android today: ContactAvatar, CallerAvatar). Circle. Initials: tone ground
 * with tone ink, Bold at .36 of the size. Photo: the image. Equal mark: the action green with the Equal glyph at .42.
 * No initials to show (no name, a phone number) and no photo: the neutral placeholder, bg/fill with the person glyph
 * in text/secondary, never a tone.
 * inContacts: a saved contact wears a contact icon, never a tick (D19). People only (never the Equal mark), at 40 and up.
 * Sizes in use: size.avatar.xxs 20, xs 24, small 32, medium 40, list 52, chat-list-compact 50, chat-list 60, xl 96.
 */
@Composable
fun EqualAvatar(
    name: String,
    modifier: Modifier = Modifier,
    size: Dp = EqualTheme.dimens.sizeAvatarMedium,
    photo: Painter? = null,
    equalMark: Boolean = false,
    tone: EqualAvatarTone = avatarToneFor(name),
    equalLabel: String = EqualKitStrings.BRAND_NAME,
    inContacts: Boolean = false,
    savedContactLabel: String = EqualKitStrings.AVATAR_SAVED_CONTACT,
) {
    val c = EqualTheme.colors
    val letters = initialsFor(name)
    val showsContact = inContacts && !equalMark && size >= EqualTheme.dimens.sizeAvatarMedium // below 40 it can't be read
    val (ground, ink) = when {
        equalMark -> c.buttonPrimary to c.textOnAction
        photo == null && letters.isEmpty() -> c.bgFill to c.textSecondary // the neutral placeholder, never a tone
        else -> when (tone) {
            EqualAvatarTone.Green -> c.componentAvatarToneGreenGround to c.componentAvatarToneGreenInk
            EqualAvatarTone.Blue -> c.componentAvatarToneBlueGround to c.componentAvatarToneBlueInk
            EqualAvatarTone.Purple -> c.componentAvatarTonePurpleGround to c.componentAvatarTonePurpleInk
            EqualAvatarTone.Orange -> c.componentAvatarToneOrangeGround to c.componentAvatarToneOrangeInk
            EqualAvatarTone.Teal -> c.componentAvatarToneTealGround to c.componentAvatarToneTealInk
            EqualAvatarTone.Pink -> c.componentAvatarTonePinkGround to c.componentAvatarTonePinkInk
            EqualAvatarTone.None -> c.bgFill to c.textSecondary // a neutral disc with no photo (D21)
        }
    }
    Box(modifier.size(size).semantics { contentDescription = if (equalMark) equalLabel else if (showsContact) savedContactLabel.format(name) else name }) {
    Box(
        modifier = Modifier
            .size(size)
            .clip(CircleShape)
            .background(ground, CircleShape),
        contentAlignment = Alignment.Center,
    ) {
        when {
            equalMark -> Icon(EqualGlyph, contentDescription = null, tint = ink, modifier = Modifier.width(size * 0.42f)) // DS ratio .42
            photo != null -> Image(photo, contentDescription = null, contentScale = ContentScale.Crop, modifier = Modifier.size(size))
            letters.isEmpty() -> Icon(Icons.Filled.Person, contentDescription = null, tint = ink, modifier = Modifier.size(size * 0.5f)) // DS: no token (placeholder glyph ratio)
            else -> Text(
                letters,
                color = ink,
                style = EqualTheme.text.roleLabel.copy(
                    fontWeight = FontWeight.Bold,
                    fontSize = with(LocalDensity.current) { (size * 0.36f).toSp() }, // DS ratio: initials at .36 of the size, and they stay there at large text sizes (iOS does the same)
                    lineHeight = with(LocalDensity.current) { (size * 0.36f).toSp() }, // DS ratio
                ),
            )
        }
    }
    if (showsContact) {
        val badge = minOf(size * 0.36f, 24.dp) // DS: no token (.36 of the size, 24 at most)
        val at = size / 2 + (size / 2 - badge / 4) * 0.70711f - badge / 2 // DS: no token (on the edge, at 45 degrees)
        Box(Modifier.offset(at, at).size(badge).background(c.bgSurface, CircleShape), contentAlignment = Alignment.Center) {
            Icon(Icons.Filled.AccountCircle, contentDescription = null, tint = c.textAction, modifier = Modifier.size(badge * 0.96f)) // DS ratio: Material's glyph fills 20 of 24, so .96 leaves the .1 ring
        }
    }
    }
}

// ── Previews ─────────────────────────────────────────────────────────────────────────────────────────────────

class BoolProvider : PreviewParameterProvider<Boolean> {
    override val values = sequenceOf(false, true)
}

@KitPreviews
@Composable
private fun TogglePreview(@PreviewParameter(BoolProvider::class) on: Boolean) {
    KitPreviewSurface {
        Row(horizontalArrangement = Arrangement.spacedBy(EqualTheme.dimens.spacingScaleMedium), verticalAlignment = Alignment.CenterVertically) {
            EqualToggle(on, {}, "Mute calls", type = EqualToggleType.Ds, onGlyph = Icons.Outlined.Notifications, offGlyph = Icons.Outlined.Notifications)
            EqualToggle(on, {}, "AI data sharing", type = EqualToggleType.Settings)
            EqualToggle(on, {}, "AI data sharing, disabled", type = EqualToggleType.Settings, enabled = false)
            EqualToggle(on, {}, "Read receipts", type = EqualToggleType.Native)
        }
    }
}

@KitPreviews
@Composable
private fun CheckboxRadioPreview(@PreviewParameter(BoolProvider::class) on: Boolean) {
    KitPreviewSurface {
        Row(horizontalArrangement = Arrangement.spacedBy(EqualTheme.dimens.spacingScaleMedium), verticalAlignment = Alignment.CenterVertically) {
            EqualCheckbox(on, {}, "Agree", style = EqualCheckboxStyle.Square)
            EqualCheckbox(on, {}, "Agree", style = EqualCheckboxStyle.Square, size = 24.dp) // DS: no token (ships at 24)
            EqualCheckbox(on, {}, "Select", style = EqualCheckboxStyle.SquareInk)
            EqualRadio(on, {}, "Mute for 8 hours")
            EqualRadio(on, {}, "Mute for 8 hours", brandTint = false)
        }
    }
}

class TextFieldStateProvider : PreviewParameterProvider<EqualTextFieldState> {
    override val values = EqualTextFieldState.entries.asSequence()
}

@KitPreviews
@Composable
private fun TextFieldPreview(@PreviewParameter(TextFieldStateProvider::class) state: EqualTextFieldState) {
    KitPreviewSurface {
        Column(verticalArrangement = Arrangement.spacedBy(EqualTheme.dimens.spacingScaleMedium)) {
            EqualTextFieldType.entries.forEach { type ->
                var text by remember { mutableStateOf(if (state == EqualTextFieldState.Filled) "Priya Sharma" else "") }
                EqualTextField(
                    value = text,
                    onValueChange = { text = it },
                    label = "Your name",
                    type = type,
                    placeholder = if (type == EqualTextFieldType.Search) "Search" else "Enter your name",
                    helper = if (state == EqualTextFieldState.Error) "Enter a name" else "We'll show this to your contacts",
                    isError = state == EqualTextFieldState.Error,
                    forceFocused = state == EqualTextFieldState.Focused,
                )
            }
        }
    }
}

@KitPreviews
@Composable
private fun ChipsPreview(@PreviewParameter(BoolProvider::class) pressed: Boolean) {
    KitPreviewSurface(EqualBrand.Messages) {
        Column(verticalArrangement = Arrangement.spacedBy(EqualTheme.dimens.spacingScaleSmall)) {
            Row(horizontalArrangement = Arrangement.spacedBy(EqualTheme.dimens.spacingScaleSmall)) {
                FilterChip("All", selected = true, onClick = {}, forcePressed = pressed)
                FilterChip("Family", selected = false, onClick = {}, forcePressed = pressed)
            }
            ActionChipStyle.entries.forEach { ActionChip("Split ₹2,400", {}, style = it, emoji = "💸") }
        }
    }
}

@KitPreviews
@Composable
private fun ActionChipEqualAiPreview() {
    KitPreviewSurface(EqualBrand.EqualAi) {
        Column(verticalArrangement = Arrangement.spacedBy(EqualTheme.dimens.spacingScaleSmall)) {
            ActionChip("Plan my week", {}, emoji = "🗓️")
            ActionChip("Track my spends", {}, style = ActionChipStyle.Suggested, emoji = "💰")
        }
    }
}

@KitPreviews
@Composable
private fun BadgeTagAvatarPreview() {
    KitPreviewSurface {
        Column(verticalArrangement = Arrangement.spacedBy(EqualTheme.dimens.spacingScaleSmall)) {
            Row(horizontalArrangement = Arrangement.spacedBy(EqualTheme.dimens.spacingScaleSmall), verticalAlignment = Alignment.CenterVertically) {
                EqualBadge(type = EqualBadgeType.Count, text = "2", contentDescription = "2 unread")
                EqualBadge(type = EqualBadgeType.Count, tone = EqualBadgeTone.Danger, text = "1", contentDescription = "1 failed")
                EqualBadge(type = EqualBadgeType.Dot, contentDescription = "Unread")
                EqualBadge(type = EqualBadgeType.Label, text = "Muted")
                EqualTag("BETA")
                EqualTag("NEW", type = EqualTagType.New)
            }
            Row(horizontalArrangement = Arrangement.spacedBy(EqualTheme.dimens.spacingScaleSmall), verticalAlignment = Alignment.CenterVertically) {
                EqualAvatar("Gaurav Singh", size = EqualTheme.dimens.sizeAvatarXs)
                EqualAvatar("Anita Rao", size = EqualTheme.dimens.sizeAvatarSmall)
                EqualAvatar("Ravi Kumar", size = EqualTheme.dimens.sizeAvatarMedium)
                EqualAvatar("Meera", size = EqualTheme.dimens.sizeAvatarList)
                EqualAvatar("", size = EqualTheme.dimens.sizeAvatarChatList, tone = EqualAvatarTone.None)
                EqualAvatar("+91 98765 43210", size = EqualTheme.dimens.sizeAvatarChatList)
                EqualAvatar("Equal", size = EqualTheme.dimens.sizeAvatarChatList, equalMark = true)
                EqualAvatar("Ravi Kumar", size = EqualTheme.dimens.sizeAvatarMedium, inContacts = true)
                EqualAvatar("Meera", size = EqualTheme.dimens.sizeAvatarChatList, inContacts = true)
            }
        }
    }
}

// Equal design system · component code for Jetpack Compose. This file lives in the design system repository at
// code/compose/Sheets.kt. Change it there: every other copy (the equal-ds plugin keeps one) is synced from it.
// Starter code built on the generated tokens: every `EqualTheme.*` name is a token in dist/ (Android resources in
// dist/android/<style>/res). code/README.md says what else it needs. A `// DS component:` line names the component a
// composable is the code for; scripts/code_index.py reads those lines into code/index.json.
//
// Sheets · Equal DS "Bottom sheets" and "Sheets, dialogs & toasts" (dialog).
// Spec: sheet-action-equal-ai.json, info-sheet-equal-ai.json (Bottom sheets page section "Info sheet · Old UI"),
// choice-sheet-equal-ai.json, dialog.json. Android follows iOS for every sheet.
package `in`.equal.ds.kit

import `in`.equal.ds.EqualTheme
import androidx.compose.animation.core.animateFloatAsState
import androidx.compose.animation.core.tween
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.interaction.MutableInteractionSource
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.ColumnScope
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.heightIn
import androidx.compose.foundation.layout.navigationBarsPadding
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.widthIn
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.AutoAwesome
import androidx.compose.material.icons.filled.Cancel
import androidx.compose.material.icons.filled.PhoneEnabled
import androidx.compose.material.icons.filled.VolumeOff
import androidx.compose.material.icons.outlined.Delete
import androidx.compose.material.icons.outlined.Notifications
import androidx.compose.material3.ExperimentalMaterial3Api
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.material.icons.filled.Close
import androidx.compose.material3.Icon
import androidx.compose.material3.ModalBottomSheet
import androidx.compose.material3.SheetState
import androidx.compose.material3.Text
import androidx.compose.material3.rememberModalBottomSheetState
import androidx.compose.runtime.Composable
import androidx.compose.runtime.SideEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.remember
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.graphicsLayer
import androidx.compose.ui.graphics.vector.ImageVector
import androidx.compose.ui.semantics.Role
import androidx.compose.ui.semantics.contentDescription
import androidx.compose.ui.semantics.heading
import androidx.compose.ui.semantics.paneTitle
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.text.style.TextDecoration
import androidx.compose.ui.tooling.preview.PreviewParameter
import androidx.compose.ui.tooling.preview.PreviewParameterProvider
import androidx.compose.ui.unit.Dp
import androidx.compose.ui.unit.dp
import androidx.compose.ui.platform.LocalView
import androidx.compose.ui.window.Dialog
import androidx.compose.ui.window.DialogWindowProvider
import androidx.compose.ui.window.DialogProperties

// ── Sheet surface ────────────────────────────────────────────────────────────────────────────────────────────

// DS component: none (the surface every bottom sheet sits on)
/**
 * Equal AI sheet surface (DSSheetSurface): bg/sheet, as every bottom sheet in both brands (component/sheet/plain and
 * /opaque are deprecated aliases, D21), 28 top corners (radius.layout.sheet), optional close (xmark.circle.fill →
 * Material Cancel, text/secondary) 16 in, optional grabber in fill/strong. Old UI sheets have
 * none (D36): pass grabber = true only for the old assistant chat sheet (the global MYA sheet).
 */
@Composable
fun EqualBottomSheetSurface(
    modifier: Modifier = Modifier,
    onClose: (() -> Unit)? = null,
    grabber: Boolean = false,
    closeLabel: String = EqualKitStrings.SHEET_CLOSE,
    content: @Composable ColumnScope.() -> Unit,
) {
    val c = EqualTheme.colors
    val d = EqualTheme.dimens
    val shape = RoundedCornerShape(topStart = d.radiusLayoutSheet, topEnd = d.radiusLayoutSheet)
    Box(
        modifier
            .fillMaxWidth()
            .clip(shape)
            .background(c.bgSheet, shape)
            .navigationBarsPadding(),
    ) {
        Column(Modifier.fillMaxWidth(), content = content)
        if (grabber) {
            Box(
                Modifier
                    .align(Alignment.TopCenter)
                    .padding(top = d.spacingScaleSmall)
                    .size(d.platformGrabberWidth, d.platformGrabberHeight)
                    .background(c.fillStrong, capsule()),
            )
        }
        if (onClose != null) {
            Box(
                Modifier
                    .align(Alignment.TopEnd)
                    // The glyph edge sits 16 (spacing.scale.medium) from the top and trailing edges inside its 44 target.
                    .padding(d.spacingScaleMedium - (d.sizeControlMinTapTarget - d.sizeIconLarge) / 2)
                    .minTapTarget()
                    .clickable(role = Role.Button, onClick = onClose)
                    .semantics { contentDescription = closeLabel },
                contentAlignment = Alignment.Center,
            ) {
                Icon(Icons.Filled.Cancel, contentDescription = null, tint = c.textSecondary, modifier = Modifier.size(d.sizeIconLarge)) // a glyph takes a text token
            }
        }
    }
}

// DS component: none (presents a bottom sheet on that surface)
/** A modal Equal AI sheet: Material ModalBottomSheet carrying the DS surface, no Material drag handle. */
@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun EqualModalBottomSheet(
    onDismissRequest: () -> Unit,
    modifier: Modifier = Modifier,
    sheetState: SheetState = rememberModalBottomSheetState(skipPartiallyExpanded = true),
    showClose: Boolean = true,
    closeLabel: String = EqualKitStrings.SHEET_CLOSE,
    content: @Composable ColumnScope.() -> Unit,
) {
    val d = EqualTheme.dimens
    ModalBottomSheet(
        onDismissRequest = onDismissRequest,
        modifier = modifier,
        sheetState = sheetState,
        shape = RoundedCornerShape(topStart = d.radiusLayoutSheet, topEnd = d.radiusLayoutSheet),
        containerColor = EqualTheme.colors.bgSheet,
        scrimColor = EqualTheme.colors.bgOverlay,
        dragHandle = null,
    ) {
        EqualBottomSheetSurface(onClose = if (showClose) onDismissRequest else null, closeLabel = closeLabel, content = content)
    }
}

// ── Sheet action ─────────────────────────────────────────────────────────────────────────────────────────────

/** Sheet action kinds (InfoSheetActionButton). These are the only outline buttons in Equal AI. */
enum class SheetActionKind { Primary, Secondary, Text, Destructive, OutlinedPrimary, OutlinedError }

// DS component: Sheet close
/**
 * Full-width capsule action inside Info sheet and its relatives: Callout 16, every capsule kind 56 high
 * (size.control.height-large) with 14 at the sides and no vertical padding, optional 18 leading glyph.
 * Primary: button/primary, Bold, text/on-action, 80% + .95 on press. Secondary: bg/raised with a stroke/medium edge,
 * SemiBold (component/sheet-action/secondary is deprecated, D21). Text: underlined Callout SemiBold, no capsule, 44 high
 * (the min tap target).
 * Outlined (primary): action 12% fill + text/action edge. Outlined (error): #FF0000 12% + #FF0000 edge. Destructive:
 * #C50000 both themes, white Bold.
 */
/**
 * Sheet close (DS 2.6.0, D23): the one close control for content sheets (lists, pickers, share, info without actions),
 * both apps. A 16 close glyph in text/primary, in a 32 circle (control/height-small) on bg/raised with a stroke/medium
 * edge, inside a 44 tap area; trailing, 16 from the top and side. Decision sheets have none: they close by swipe and
 * their Text way out (D22). No Cancel or Done text in a sheet's top row.
 */
@Composable
fun EqualSheetClose(onClick: () -> Unit, modifier: Modifier = Modifier, label: String = EqualKitStrings.SHEET_CLOSE) {
    val c = EqualTheme.colors
    val d = EqualTheme.dimens
    Box(
        modifier.size(d.sizeControlMinTapTarget)
            .clickable(role = Role.Button, onClickLabel = label, onClick = onClick)
            .semantics { contentDescription = label },
        contentAlignment = Alignment.Center,
    ) {
        Box(
            Modifier.size(d.sizeControlHeightSmall).clip(CircleShape).background(c.bgRaised, CircleShape)
                .border(d.strokeBorder, c.strokeMedium, CircleShape),
            contentAlignment = Alignment.Center,
        ) { Icon(Icons.Filled.Close, contentDescription = null, tint = c.textPrimary, modifier = Modifier.size(d.sizeIconSmall)) }
    }
}

// DS component: Sheet action · Old UI (partial: has the kinds from before D22: Outline is still called secondary, two removed kinds remain, and Primary has no Loading or Disabled state)
@Composable
fun SheetAction(
    label: String,
    onClick: () -> Unit,
    modifier: Modifier = Modifier,
    kind: SheetActionKind = SheetActionKind.Primary,
    icon: ImageVector? = null,
    forcePressed: Boolean = false,
) {
    val c = EqualTheme.colors
    val d = EqualTheme.dimens
    val reduceMotion = rememberReduceMotion()
    val interaction = remember { MutableInteractionSource() }
    val down = rememberPressed(interaction, forcePressed)
    val shape = capsule()
    val pressedAlpha = EqualTheme.values.opacityPressed
    data class Look(val fill: Color, val ink: Color, val edge: Color?, val bold: Boolean)
    val look = when (kind) {
        SheetActionKind.Primary -> Look(c.buttonPrimary, c.textOnAction, null, true)
        SheetActionKind.Secondary -> Look(c.bgRaised, c.textPrimary, c.strokeMedium, false)
        SheetActionKind.Text -> Look(Color.Transparent, c.textPrimary, null, false)
        SheetActionKind.Destructive -> Look(c.componentSheetActionDestructive, c.componentSheetActionOnDestructive, null, true)
        SheetActionKind.OutlinedPrimary -> Look(c.componentSheetActionOutlinedTint, c.textAction, c.textAction, false) // an action-coloured edge is text/action
        SheetActionKind.OutlinedError -> Look(c.componentSheetActionDangerTint, c.componentSheetActionDanger, c.componentSheetActionDanger, false)
    }
    val scale by animateFloatAsState(
        targetValue = if (down && kind == SheetActionKind.Primary && !reduceMotion) 0.95f else 1f, // DS: no token (pressed scale .95)
        animationSpec = tween(EqualTheme.motion.durationQuick),
        label = "sheetActionScale",
    )
    // Android type: iOS Callout SemiBold maps to text.role.button (LabelLarge 14/20 SemiBold); Bold for primary / destructive.
    val style = (if (look.bold) EqualTheme.text.roleButton.copy(fontWeight = FontWeight.Bold) else EqualTheme.text.roleButton)
        .let { if (kind == SheetActionKind.Text) it.copy(textDecoration = TextDecoration.Underline) else it }

    Row(
        modifier = modifier
            .fillMaxWidth()
            // Every capsule kind is 56 tall; the Text kind has no capsule and keeps the 44 tap height.
            .heightIn(min = if (kind == SheetActionKind.Text) d.sizeControlMinTapTarget else d.sizeControlHeightLarge)
            .graphicsLayer {
                scaleX = scale
                scaleY = scale
                alpha = if (down && kind == SheetActionKind.Primary) pressedAlpha else 1f
            }
            .clip(shape)
            .background(look.fill, shape)
            .then(if (look.edge != null) Modifier.border(d.strokeThin, look.edge, shape) else Modifier)
            .clickable(interactionSource = interaction, indication = null, role = Role.Button, onClick = onClick)
            .padding(horizontal = d.spacingOptical14),
        horizontalArrangement = Arrangement.spacedBy(d.spacingScaleSmall, Alignment.CenterHorizontally),
        verticalAlignment = Alignment.CenterVertically,
    ) {
        if (icon != null) Icon(icon, contentDescription = null, tint = look.ink, modifier = Modifier.size(18.dp)) // DS: no token (sheet glyph 18)
        Text(label, style = style, color = look.ink, textAlign = TextAlign.Center)
    }
}

// ── Info sheet ───────────────────────────────────────────────────────────────────────────────────────────────

// DS component: Info sheet · Old UI
/**
 * Info sheet · Old UI (InfoSheet): an 80 3D illustration (120 for Unmute) 24 from the top, Title 2 SemiBold,
 * optional subtitle and body in text/secondary (never faded text, D21), then the Sheet actions: primary 28 below,
 * secondary 16 below that, and 32 to
 * the bottom. The second action is the Text way out unless a sheet names another kind (D22). Close is xmark.circle.fill 16 in. Put it inside [EqualModalBottomSheet] or [EqualBottomSheetSurface].
 */
@Composable
fun InfoSheetContent(
    title: String,
    modifier: Modifier = Modifier,
    subtitle: String? = null,
    body: String? = null,
    illustrationSize: Dp = 80.dp, // DS: no token (Info sheet art 80; 120 = size.illustration.large for Unmute)
    illustration: (@Composable () -> Unit)? = null,
    primary: (@Composable () -> Unit)? = null,
    secondary: (@Composable () -> Unit)? = null,
) {
    val c = EqualTheme.colors
    val d = EqualTheme.dimens
    Column(
        modifier
            .fillMaxWidth()
            .padding(horizontal = d.spacingLayoutSheetMargin)
            .padding(top = d.spacingScaleLarge, bottom = d.spacingScaleXl)
            .semantics { paneTitle = title },
        horizontalAlignment = Alignment.CenterHorizontally,
    ) {
        if (illustration != null) {
            Box(Modifier.size(illustrationSize), contentAlignment = Alignment.Center) { illustration() }
            Spacer(Modifier.height(d.spacingScaleMedium))
        }
        Text(
            title,
            style = EqualTheme.text.roleSheetTitle.copy(fontWeight = FontWeight.SemiBold),
            color = c.textPrimary,
            textAlign = TextAlign.Center,
            modifier = Modifier.semantics { heading() },
        )
        if (subtitle != null) {
            Spacer(Modifier.height(d.spacingScaleXs))
            Text(subtitle, style = EqualTheme.text.roleDescription, color = c.textSecondary, textAlign = TextAlign.Center)
        }
        if (body != null) {
            Spacer(Modifier.height(d.spacingScaleSmall))
            Text(body, style = EqualTheme.text.roleDescription, color = c.textSecondary, textAlign = TextAlign.Center)
        }
        if (primary != null) {
            Spacer(Modifier.height(d.spacingOptical28))
            primary()
        }
        if (secondary != null) {
            Spacer(Modifier.height(d.spacingScaleMedium))
            secondary()
        }
    }
}

/** Info sheet kinds as shipped (art and copy differ; the layout is the same). */
enum class InfoSheetKind { DeleteChat, Permission, Unmute, RevokeConsent }

// DS component: Info sheet · Old UI
/** One shipped Info sheet, with its action pair. */
@Composable
fun InfoSheet(
    kind: InfoSheetKind,
    onPrimary: () -> Unit,
    onSecondary: () -> Unit,
    onClose: () -> Unit,
    modifier: Modifier = Modifier,
    callerName: String = EqualKitStrings.TIMELINE_CALLER, // Unmute: pass the muted caller's name
) {
    val c = EqualTheme.colors
    val d = EqualTheme.dimens
    EqualBottomSheetSurface(modifier, onClose = onClose) {
        when (kind) {
            InfoSheetKind.DeleteChat -> InfoSheetContent(
                title = EqualKitStrings.SHEET_DELETE_CHAT_TITLE,
                body = EqualKitStrings.SHEET_DELETE_CHAT_BODY,
                illustration = { Icon(Icons.Outlined.Delete, null, tint = c.textSecondary, modifier = Modifier.size(d.sizeIllustrationSmall)) },
                primary = { SheetAction(EqualKitStrings.COMMON_DELETE, onPrimary, kind = SheetActionKind.Destructive, icon = Icons.Outlined.Delete) },
                secondary = { SheetAction(EqualKitStrings.COMMON_CANCEL, onSecondary, kind = SheetActionKind.Text) }, // the Text way out (D22)
            )
            InfoSheetKind.Permission -> InfoSheetContent(
                title = EqualKitStrings.SHEET_PERMISSION_TITLE,
                body = EqualKitStrings.SHEET_PERMISSION_BODY,
                illustration = { Icon(Icons.Outlined.Notifications, null, tint = c.textSecondary, modifier = Modifier.size(d.sizeIllustrationSmall)) },
                primary = { SheetAction(EqualKitStrings.SHEET_PERMISSION_ACTION, onPrimary) },
                secondary = { SheetAction(EqualKitStrings.SHEET_PERMISSION_DISMISS, onSecondary, kind = SheetActionKind.Text) },
            )
            InfoSheetKind.Unmute -> UnmuteSheetContent(name = callerName, onUnmute = onPrimary)
            InfoSheetKind.RevokeConsent -> InfoSheetContent(
                title = EqualKitStrings.SHEET_REVOKE_TITLE,
                body = EqualKitStrings.SHEET_REVOKE_BODY,
                primary = { SheetAction(EqualKitStrings.SHEET_REVOKE_ACTION, onPrimary, kind = SheetActionKind.OutlinedError) },
                secondary = { SheetAction(EqualKitStrings.COMMON_CANCEL, onSecondary, kind = SheetActionKind.Text) }, // the Text way out (D22)
            )
        }
    }
}

// DS component: Info sheet · Old UI
/**
 * Info sheet · Old UI, Kind=Unmute (MutedContactsView): unmutes a muted caller. 120 art (size.illustration.large;
 * stand-in: the mute glyph, volume_off, at size.illustration.medium in text/secondary), "Unmute <name>?", the body
 * "You'll start receiving calls from this caller again.", and ONE primary Sheet action "Unmute" (no secondary; the
 * close dismisses). Pressed: opacity.pressed (80%) and 0.95 scale. [pressed] forces the look for previews.
 */
@Composable
fun UnmuteSheet(
    name: String,
    onUnmute: () -> Unit,
    onClose: () -> Unit,
    modifier: Modifier = Modifier,
    pressed: Boolean = false,
    title: String = EqualKitStrings.sheetUnmuteTitle(name),
    body: String = EqualKitStrings.SHEET_UNMUTE_BODY,
    actionLabel: String = EqualKitStrings.SHEET_UNMUTE_ACTION,
) {
    EqualBottomSheetSurface(modifier, onClose = onClose) {
        UnmuteSheetContent(name = name, onUnmute = onUnmute, pressed = pressed, title = title, body = body, actionLabel = actionLabel)
    }
}

@Composable
private fun UnmuteSheetContent(
    name: String,
    onUnmute: () -> Unit,
    pressed: Boolean = false,
    title: String = EqualKitStrings.sheetUnmuteTitle(name),
    body: String = EqualKitStrings.SHEET_UNMUTE_BODY,
    actionLabel: String = EqualKitStrings.SHEET_UNMUTE_ACTION,
) {
    val c = EqualTheme.colors
    val d = EqualTheme.dimens
    InfoSheetContent(
        title = title,
        body = body,
        illustrationSize = d.sizeIllustrationLarge,
        illustration = { Icon(Icons.Filled.VolumeOff, null, tint = c.textSecondary, modifier = Modifier.size(d.sizeIllustrationMedium)) },
        primary = { SheetAction(actionLabel, onUnmute, kind = SheetActionKind.Primary, forcePressed = pressed) },
    )
}

// ── Choice sheet ─────────────────────────────────────────────────────────────────────────────────────────────

// DS component: Choice sheet · Old UI (partial: the second action is still the outline capsule; D22 makes it Text)
/**
 * Choice sheet · Old UI (ChoiceSheet): header leading 24, trailing 64 with a close, top 28; title over footnote in
 * text/secondary, 4 apart. Two Sheet actions 16 apart, 28 below the header, 24 from the bottom.
 */
@Composable
fun ChoiceSheet(
    title: String,
    detail: String,
    primaryLabel: String,
    secondaryLabel: String,
    onPrimary: () -> Unit,
    onSecondary: () -> Unit,
    onClose: () -> Unit,
    modifier: Modifier = Modifier,
) {
    val c = EqualTheme.colors
    val d = EqualTheme.dimens
    EqualBottomSheetSurface(modifier, onClose = onClose) {
        Column(Modifier.padding(start = d.spacingScaleLarge, end = 64.dp, top = d.spacingOptical28)) { // DS: no token (trailing 64 with close)
            Text(title, style = EqualTheme.text.roleCardTitle, color = c.textPrimary, modifier = Modifier.semantics { heading() })
            Spacer(Modifier.height(d.spacingScaleXs))
            Text(detail, style = EqualTheme.text.roleHelper, color = c.textSecondary)
        }
        Column(
            Modifier.padding(start = d.spacingScaleLarge, end = d.spacingScaleLarge, top = d.spacingOptical28, bottom = d.spacingScaleLarge),
            verticalArrangement = Arrangement.spacedBy(d.spacingScaleMedium),
        ) {
            SheetAction(primaryLabel, onPrimary, icon = Icons.Filled.AutoAwesome)
            SheetAction(secondaryLabel, onSecondary, kind = SheetActionKind.Secondary, icon = Icons.Filled.PhoneEnabled)
        }
    }
}

// ── Dialog ───────────────────────────────────────────────────────────────────────────────────────────────────

// DS component: Dialog
/**
 * Dialog card (Equal AI ModalDialog): bg/surface with a stroke/subtle edge, radius layout/sheet 28, max width 360,
 * elevation.level3. Padding 20 top, 24 sides, 0 bottom (20 when there is no second action). Title sheetTitle, 8 to the
 * description in text/secondary; the actions 24 below the text: a Large destructive action with the optional Text
 * action straight under it, no gap. A close x at the top trailing corner ([showClose], named by [closeLabel]): a 16
 * plain close glyph in text/secondary, its box 16 from the top and trailing edges, in a 44 tap area; it calls
 * [onDismiss]. The title keeps 24 of trailing room so it clears the x. Keep dialogs for destructive or irreversible
 * choices.
 */
@Composable
fun EqualDialogCard(
    title: String,
    description: String,
    confirmLabel: String,
    onConfirm: () -> Unit,
    modifier: Modifier = Modifier,
    dismissLabel: String? = EqualKitStrings.COMMON_CANCEL,
    onDismiss: () -> Unit = {},
    showClose: Boolean = true,
    closeLabel: String = EqualKitStrings.SHEET_CLOSE,
) {
    val c = EqualTheme.colors
    val d = EqualTheme.dimens
    val shape = RoundedCornerShape(d.radiusLayoutSheet)
    Box(
        modifier
            .widthIn(max = 360.dp) // DS: no token (dialog max width 360)
            .equalShadow(EqualElevation.Level3, shape)
            .background(c.bgSurface, shape)
            .border(d.strokeThin, c.strokeSubtle, shape)
            .semantics { paneTitle = title },
    ) {
        Column(
            Modifier.padding(
                start = d.spacingScaleLarge,
                end = d.spacingScaleLarge,
                top = d.spacingScaleComfortable,
                bottom = if (dismissLabel == null) d.spacingScaleComfortable else 0.dp, // the Text action closes the card
            ),
        ) {
            Text(
                title,
                style = EqualTheme.text.roleSheetTitle,
                color = c.textPrimary,
                modifier = Modifier
                    .padding(end = if (showClose) d.spacingScaleLarge else 0.dp) // keeps the title clear of the close
                    .semantics { heading() },
            )
            Spacer(Modifier.height(d.spacingScaleSmall))
            Text(description, style = EqualTheme.text.roleDescription, color = c.textSecondary)
            Spacer(Modifier.height(d.spacingScaleLarge))
            EqualButton(confirmLabel, onConfirm, kind = EqualButtonKind.Destructive, size = EqualButtonSize.Large, fullWidth = true)
            if (dismissLabel != null) {
                EqualButton(dismissLabel, onDismiss, kind = EqualButtonKind.Text, size = EqualButtonSize.Large, fullWidth = true)
            }
        }
        if (showClose) {
            Box(
                Modifier
                    .align(Alignment.TopEnd)
                    // The 16 glyph box sits 16 (spacing.scale.medium) from the top and trailing edges inside its 44 target.
                    .padding(d.spacingScaleMedium - (d.sizeControlMinTapTarget - d.sizeIconSmall) / 2)
                    .size(d.sizeControlMinTapTarget)
                    .clickable(role = Role.Button, onClickLabel = closeLabel, onClick = onDismiss)
                    .semantics { contentDescription = closeLabel },
                contentAlignment = Alignment.Center,
            ) {
                Icon(Icons.Filled.Close, contentDescription = null, tint = c.textSecondary, modifier = Modifier.size(d.sizeIconSmall)) // the plain x, not the circle
            }
        }
    }
}

// DS component: Dialog
/**
 * The dialog: the card centred over the bg/overlay scrim (the one behind every sheet and dialog; component/media/scrim
 * is only for photos and video, D21), 32 from the screen edges. The platform dim is turned off so the DS scrim is the
 * only one. The close x and the Text action both call [onDismissRequest].
 */
@Composable
fun EqualDialog(
    title: String,
    description: String,
    confirmLabel: String,
    onConfirm: () -> Unit,
    onDismissRequest: () -> Unit,
    dismissLabel: String? = EqualKitStrings.COMMON_CANCEL,
    showClose: Boolean = true,
    closeLabel: String = EqualKitStrings.SHEET_CLOSE,
) {
    Dialog(
        onDismissRequest = onDismissRequest,
        properties = DialogProperties(usePlatformDefaultWidth = false, decorFitsSystemWindows = false),
    ) {
        val window = (LocalView.current.parent as? DialogWindowProvider)?.window
        SideEffect { window?.setDimAmount(0f) }
        EqualDialogScrim {
            EqualDialogCard(
                title, description, confirmLabel, onConfirm,
                dismissLabel = dismissLabel, onDismiss = onDismissRequest, showClose = showClose, closeLabel = closeLabel,
            )
        }
    }
}

// DS helper: the scrim behind Dialog
@Composable
fun EqualDialogScrim(content: @Composable () -> Unit) {
    Box(
        Modifier
            .fillMaxSize()
            .background(EqualTheme.colors.bgOverlay)
            .padding(EqualTheme.dimens.spacingScaleXl),
        contentAlignment = Alignment.Center,
    ) { content() }
}

// ── Previews ─────────────────────────────────────────────────────────────────────────────────────────────────

class SheetActionKindProvider : PreviewParameterProvider<SheetActionKind> {
    override val values = SheetActionKind.entries.asSequence()
}

@KitPreviews
@Composable
private fun SheetActionPreview(@PreviewParameter(SheetActionKindProvider::class) kind: SheetActionKind) {
    KitPreviewSurface {
        Column(verticalArrangement = Arrangement.spacedBy(EqualTheme.dimens.spacingScaleSmall)) {
            SheetAction("Open settings", {}, kind = kind)
            SheetAction("Open settings", {}, kind = kind, icon = Icons.Outlined.Delete, forcePressed = true)
        }
    }
}

class InfoSheetKindProvider : PreviewParameterProvider<InfoSheetKind> {
    override val values = InfoSheetKind.entries.asSequence()
}

@KitPreviews
@Composable
private fun InfoSheetPreview(@PreviewParameter(InfoSheetKindProvider::class) kind: InfoSheetKind) {
    KitPreviewSurface { InfoSheet(kind, {}, {}, {}) }
}

@KitPreviews
@Composable
private fun UnmuteSheetPressedPreview() {
    KitPreviewSurface { UnmuteSheet(name = "Ravi", onUnmute = {}, onClose = {}, pressed = true) }
}

@KitPreviews
@Composable
private fun ChoiceSheetPreview() {
    KitPreviewSurface {
        ChoiceSheet("Select how to make this call", "Equal can call for you, or you can call yourself.", "Let Equal call", "Call myself", {}, {}, {})
    }
}

@KitPreviews
@Composable
private fun DialogPreview(@PreviewParameter(BoolProvider::class) secondary: Boolean) {
    EqualKitTheme {
        EqualDialogScrim {
            EqualDialogCard(
                "Delete this recording?",
                "The recording and its summary will be removed from this phone.",
                "Delete",
                {},
                dismissLabel = if (secondary) "Cancel" else null,
            )
        }
    }
}

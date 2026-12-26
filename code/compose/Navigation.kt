// Equal design system · component code for Jetpack Compose. This file lives in the design system repository at
// code/compose/Navigation.kt. Change it there: every other copy (the equal-ds plugin keeps one) is synced from it.
// Starter code built on the generated tokens: every `EqualTheme.*` name is a token in dist/ (Android resources in
// dist/android/<style>/res). code/README.md says what else it needs. A `// DS component:` line names the component a
// composable is the code for; scripts/code_index.py reads those lines into code/index.json.
//
// Navigation · Equal DS "Navigation" (Equal AI bars). Spec: top-bar-equal-ai.json, tab-bar-equal-ai.json,
// equal-button-equal-ai.json. Android follows iOS for every bar: the same 44 top bar with a centred title (not the
// Material TopAppBar 64), the same floating pill of two tabs with the Equal button beside it (not the custom 75 pill with a 67 orb).
package `in`.equal.ds.kit

import `in`.equal.ds.EqualBrand
import `in`.equal.ds.EqualTheme
import androidx.compose.foundation.ExperimentalFoundationApi
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.combinedClickable
import androidx.compose.foundation.interaction.MutableInteractionSource
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.selection.selectable
import androidx.compose.foundation.selection.selectableGroup
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.automirrored.filled.ArrowBack
import androidx.compose.material.icons.filled.Chat
import androidx.compose.material.icons.filled.Person
import androidx.compose.material.icons.outlined.ChatBubbleOutline
import androidx.compose.material.icons.outlined.Settings
import androidx.compose.material3.Icon
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.remember
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.draw.drawBehind
import androidx.compose.ui.graphics.Brush
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.drawscope.Stroke
import androidx.compose.ui.graphics.painter.Painter
import androidx.compose.ui.graphics.vector.ImageVector
import androidx.compose.ui.hapticfeedback.HapticFeedbackType
import androidx.compose.ui.platform.LocalHapticFeedback
import androidx.compose.ui.semantics.Role
import androidx.compose.ui.semantics.contentDescription
import androidx.compose.ui.semantics.heading
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.tooling.preview.PreviewParameter
import androidx.compose.ui.tooling.preview.PreviewParameterProvider
import androidx.compose.ui.unit.dp

// ── Top bar ──────────────────────────────────────────────────────────────────────────────────────────────────

// DS component: Top bar (Old UI)
/**
 * Top bar · Equal AI: height platform/top-bar/height (44), bg/primary, appBarTitle centred in text/primary, back
 * chevron and up to one trailing icon in text/action, each a 44 tap target.
 */
@Composable
fun TopBar(
    title: String,
    modifier: Modifier = Modifier,
    onBack: (() -> Unit)? = null,
    trailingIcon: ImageVector? = null,
    trailingLabel: String? = null,
    onTrailing: () -> Unit = {},
    backLabel: String = EqualKitStrings.NAV_BACK,
) {
    val c = EqualTheme.colors
    val d = EqualTheme.dimens
    Box(
        modifier
            .fillMaxWidth()
            .height(d.platformTopBarHeight)
            .background(c.bgPrimary)
            .padding(horizontal = d.spacingScaleXs),
    ) {
        if (onBack != null) {
            Box(
                Modifier
                    .align(Alignment.CenterStart)
                    .minTapTarget()
                    .clickable(role = Role.Button, onClick = onBack)
                    .semantics { contentDescription = backLabel },
                contentAlignment = Alignment.Center,
            ) { Icon(Icons.AutoMirrored.Filled.ArrowBack, null, tint = c.textAction, modifier = Modifier.size(d.sizeIconLarge)) }
        }
        Text(
            title,
            style = EqualTheme.text.roleAppBarTitle,
            color = c.textPrimary,
            maxLines = 1,
            overflow = TextOverflow.Ellipsis,
            textAlign = TextAlign.Center,
            modifier = Modifier
                .align(Alignment.Center)
                .padding(horizontal = d.sizeControlMinTapTarget)
                .semantics { heading() },
        )
        if (trailingIcon != null) {
            Box(
                Modifier
                    .align(Alignment.CenterEnd)
                    .minTapTarget()
                    .clickable(role = Role.Button, onClick = onTrailing)
                    .semantics { contentDescription = trailingLabel ?: title },
                contentAlignment = Alignment.Center,
            ) { Icon(trailingIcon, null, tint = c.textAction, modifier = Modifier.size(d.sizeIconLarge)) }
        }
    }
}

// ── Tab bar ──────────────────────────────────────────────────────────────────────────────────────────────────

enum class EqualTab { Chats, You }

// DS component: Tab bar (Old UI)
/**
 * Tab bar · Old UI (MainTabView): a floating capsule that hugs the two tabs, Chats (chat ↔ chat.fill when selected →
 * Material ChatBubbleOutline ↔ Chat) and You, with the Equal button to its right, 16 from it; the pair is centred in a
 * 70 row with no bar background and no top hairline. Pill: padding 4 all round, tabs 89 × 54, 4 apart (190 × 62),
 * fill/control in light and bg/glass in dark, a hairline stroke/subtle edge, elevation.level2. The selected tab sits on
 * its own capsule chip of fill/subtle and is text/action; unselected text/primary; icon 24, micro label, 2 apart. You:
 * the avatar when [userPhoto] or a name is given, else a 24 circle of fill/medium with the person glyph (12) in
 * text/secondary; selected, it gets a 1.5 text/action ring.
 */
@Composable
fun EqualTabBar(
    selected: EqualTab,
    onSelect: (EqualTab) -> Unit,
    userName: String,
    onEqualTap: () -> Unit,
    onEqualHold: () -> Unit,
    modifier: Modifier = Modifier,
    chatsLabel: String = EqualKitStrings.NAV_TAB_CHATS,
    youLabel: String = EqualKitStrings.NAV_TAB_YOU,
    userPhoto: Painter? = null,
) {
    val c = EqualTheme.colors
    val d = EqualTheme.dimens
    val shape = capsule()
    val pillFill = if (LocalKitDarkTheme.current) c.bgGlass else c.fillControl // the pill as Figma draws it
    Row(
        modifier
            .fillMaxWidth()
            .height(70.dp), // DS: no token (tab row 70, the Equal button's box)
        verticalAlignment = Alignment.CenterVertically,
        horizontalArrangement = Arrangement.spacedBy(d.spacingScaleMedium, Alignment.CenterHorizontally),
    ) {
        Row(
            Modifier
                .equalShadow(EqualElevation.Level2, shape)
                .background(pillFill, shape)
                .border(d.strokeHairline, c.strokeSubtle, shape)
                .padding(d.spacingScaleXs)
                .selectableGroup(),
            verticalAlignment = Alignment.CenterVertically,
            horizontalArrangement = Arrangement.spacedBy(d.spacingScaleXs),
        ) {
            TabItem(EqualTab.Chats, chatsLabel, selected == EqualTab.Chats, onSelect) { tint ->
                Icon(if (selected == EqualTab.Chats) Icons.Filled.Chat else Icons.Outlined.ChatBubbleOutline, null, tint = tint, modifier = Modifier.size(d.sizeIconLarge))
            }
            TabItem(EqualTab.You, youLabel, selected == EqualTab.You, onSelect) { tint ->
                val ring = d.strokeSelection
                Box(
                    Modifier
                        .size(d.sizeAvatarXs)
                        // The selected ring sits outside the 24 avatar, so it never changes the layout.
                        .then(
                            if (selected == EqualTab.You) Modifier.drawBehind {
                                drawCircle(tint, radius = size.minDimension / 2 + ring.toPx() / 2, style = Stroke(ring.toPx()))
                            } else Modifier,
                        ),
                    contentAlignment = Alignment.Center,
                ) {
                    if (userPhoto != null || userName.isNotBlank()) {
                        EqualAvatar(userName, size = d.sizeAvatarXs, photo = userPhoto)
                    } else {
                        Box(Modifier.size(d.sizeAvatarXs).background(c.fillMedium, CircleShape), contentAlignment = Alignment.Center) {
                            Icon(Icons.Filled.Person, null, tint = c.textSecondary, modifier = Modifier.size(d.sizeIconXs))
                        }
                    }
                }
            }
        }
        EqualTabButton(onTap = onEqualTap, onHold = onEqualHold)
    }
}

@Composable
private fun TabItem(
    tab: EqualTab,
    label: String,
    selected: Boolean,
    onSelect: (EqualTab) -> Unit,
    modifier: Modifier = Modifier,
    icon: @Composable (tint: androidx.compose.ui.graphics.Color) -> Unit,
) {
    val c = EqualTheme.colors
    val tint = if (selected) c.textAction else c.textPrimary
    val chip = capsule()
    Column(
        modifier
            .size(width = 89.dp, height = 54.dp) // DS: no token (tab 89 × 54; with 4 around, a 190 × 62 pill)
            .then(if (selected) Modifier.background(c.fillSubtle, chip) else Modifier) // the selected tab sits on its chip
            .selectable(
                selected = selected,
                role = Role.Tab,
                interactionSource = remember { MutableInteractionSource() },
                indication = null,
                onClick = { onSelect(tab) },
            ),
        horizontalAlignment = Alignment.CenterHorizontally,
        verticalArrangement = Arrangement.spacedBy(EqualTheme.dimens.spacingScaleXxs, Alignment.CenterVertically),
    ) {
        icon(tint)
        Text(label, style = EqualTheme.text.roleMicro, color = tint)
    }
}

// DS component: Equal button (Old UI) (partial: draws a stand-in for the Equal button art)
/**
 * Equal button · Old UI (GlobalMYAButton): a 70 box holding a 56 disc, floating beside the tab pill.
 * Tap opens the hub; hold starts a voice note (heavy haptic → LongPress here).
 * The real art is the AvatarAssistant illustration (light/dark); until it ships as an Android drawable this draws the
 * art's own gradient, top to bottom (#76E136 → #00B140 in light, #5ACE31 → #BAFF29 in dark), with the toast shadow on
 * the disc and the Equal mark 20 wide in text/on-action.
 */
@OptIn(ExperimentalFoundationApi::class)
@Composable
fun EqualTabButton(
    onTap: () -> Unit,
    onHold: () -> Unit,
    modifier: Modifier = Modifier,
    contentDescription: String = EqualKitStrings.BRAND_NAME,
    clickLabel: String = EqualKitStrings.NAV_EQUAL_BUTTON_CLICK,
    longClickLabel: String = EqualKitStrings.NAV_EQUAL_BUTTON_LONG_CLICK,
) {
    val c = EqualTheme.colors
    val d = EqualTheme.dimens
    val haptics = LocalHapticFeedback.current
    val art = if (LocalKitDarkTheme.current) {
        Brush.verticalGradient(listOf(Color(0xFF5ACE31), Color(0xFFBAFF29))) // DS: no token (Equal button art, AvatarAssistant dark)
    } else {
        Brush.verticalGradient(listOf(Color(0xFF76E136), Color(0xFF00B140))) // DS: no token (Equal button art, AvatarAssistant light)
    }
    Box(
        modifier
            .size(70.dp) // DS: no token (Equal button 70, DSSize.fixed.pt70)
            .clip(CircleShape)
            .combinedClickable(
                role = Role.Button,
                onClickLabel = clickLabel,
                onLongClickLabel = longClickLabel,
                onLongClick = {
                    haptics.performHapticFeedback(HapticFeedbackType.LongPress)
                    onHold()
                },
                onClick = onTap,
            )
            .semantics { this.contentDescription = contentDescription },
        contentAlignment = Alignment.Center,
    ) {
        Box(
            Modifier
                .size(56.dp) // DS: no token (the disc inside the 70 art)
                .equalShadow(EqualElevation.Toast, CircleShape)
                .background(art, CircleShape),
            contentAlignment = Alignment.Center,
        ) {
            Icon(EqualGlyph, null, tint = c.textOnAction, modifier = Modifier.width(d.sizeIconMedium)) // the mark 20 wide, the label colour on the art
        }
    }
}

// ── Previews ─────────────────────────────────────────────────────────────────────────────────────────────────

class BackProvider : PreviewParameterProvider<Boolean> {
    override val values = sequenceOf(true, false)
}

@KitPreviews
@Composable
private fun TopBarPreview(@PreviewParameter(BackProvider::class) back: Boolean) {
    EqualKitTheme { TopBar("Call preferences", onBack = if (back) ({}) else null, trailingIcon = Icons.Outlined.Settings, trailingLabel = "Settings") }
}

class TabProvider : PreviewParameterProvider<EqualTab> {
    override val values = EqualTab.entries.asSequence()
}

@KitPreviews
@Composable
private fun TabBarPreview(@PreviewParameter(TabProvider::class) tab: EqualTab) {
    KitPreviewSurface(EqualBrand.EqualAi) {
        Column {
            Spacer(Modifier.height(EqualTheme.dimens.spacingScaleXl))
            EqualTabBar(tab, {}, userName = "Priya Sharma", onEqualTap = {}, onEqualHold = {})
            Spacer(Modifier.height(EqualTheme.dimens.spacingScaleMedium))
            EqualTabBar(tab, {}, userName = "", onEqualTap = {}, onEqualHold = {})
        }
    }
}

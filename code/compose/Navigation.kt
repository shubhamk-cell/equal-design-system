// Equal design system · component code for Jetpack Compose. This file lives in the design system repository at
// code/compose/Navigation.kt. Change it there: every other copy (the equal-ds plugin keeps one) is synced from it.
// Starter code built on the generated tokens: every `EqualTheme.*` name is a token in dist/ (Android resources in
// dist/android/<style>/res). code/README.md says what else it needs. A `// DS component:` line names the component a
// composable is the code for; scripts/code_index.py reads those lines into code/index.json.
//
// Navigation · Equal DS "Navigation" (Equal AI bars). Spec: top-bar-equal-ai.json, tab-bar-equal-ai.json,
// equal-button-equal-ai.json. Android follows iOS for every bar: the same 44 top bar with a centred title (not the
// Material TopAppBar 64), the same two tabs and the floating Equal button (not the custom 75 pill with a 67 orb).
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
import androidx.compose.material.icons.outlined.ChatBubbleOutline
import androidx.compose.material.icons.outlined.Settings
import androidx.compose.material3.Icon
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.remember
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.Brush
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
 * Tab bar · Equal AI (MainTabView): two tabs, Chats (chat ↔ chat.fill when selected → Material ChatBubbleOutline ↔
 * Chat) and You (your avatar). Selected tint text/action, unselected text/primary, micro labels. Drawn as the floating
 * bar with the Equal button floating 20 in from the right. iOS draws it in bg/glass; Android draws glass as a solid
 * slab, so here it is bg/surface with a stroke/medium hairline and elevation.level2 (D21).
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
) {
    val c = EqualTheme.colors
    val d = EqualTheme.dimens
    val shape = capsule()
    Row(
        modifier
            .fillMaxWidth()
            .padding(start = d.spacingScaleMedium, end = d.spacingScaleComfortable, bottom = d.spacingScaleSmall),
        verticalAlignment = Alignment.CenterVertically,
        horizontalArrangement = Arrangement.spacedBy(d.spacingScaleMedium),
    ) {
        Row(
            Modifier
                .weight(1f)
                .height(d.platformTabBarHeight + d.spacingScaleCompact)
                .equalShadow(EqualElevation.Level2, shape)
                .clip(shape)
                .background(c.bgSurface, shape) // Android's solid slab for bg/glass chrome
                .border(d.strokeHairline, c.strokeMedium, shape)
                .selectableGroup(),
            verticalAlignment = Alignment.CenterVertically,
        ) {
            TabItem(EqualTab.Chats, chatsLabel, selected == EqualTab.Chats, onSelect, Modifier.weight(1f)) { tint ->
                Icon(if (selected == EqualTab.Chats) Icons.Filled.Chat else Icons.Outlined.ChatBubbleOutline, null, tint = tint, modifier = Modifier.size(d.sizeIconLarge))
            }
            TabItem(EqualTab.You, youLabel, selected == EqualTab.You, onSelect, Modifier.weight(1f)) { tint ->
                Box(
                    Modifier
                        .size(d.sizeAvatarXs + d.strokeMedium * 2)
                        .then(if (selected == EqualTab.You) Modifier.border(d.strokeMedium, tint, CircleShape) else Modifier),
                    contentAlignment = Alignment.Center,
                ) { EqualAvatar(userName, size = d.sizeAvatarXs) }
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
    Column(
        modifier
            .minTapTarget()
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
 * Equal button · Equal AI (GlobalMYAButton): the assistant art at 70 with the toast shadow, floating on the tab row.
 * Tap opens the hub; hold starts a voice note (heavy haptic → LongPress here).
 * The real art is the AvatarAssistant illustration (light/dark); until it ships as an Android drawable this draws
 * DSGradient.brand (color.brand.lime → color.brand.green) with the Equal glyph.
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
    Box(
        modifier
            .size(70.dp) // DS: no token (Equal button 70, DSSize.fixed.pt70)
            .equalShadow(EqualElevation.Toast, CircleShape)
            .clip(CircleShape)
            .background(Brush.linearGradient(listOf(c.brandLime, c.brandGreen)), CircleShape)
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
        Icon(EqualGlyph, null, tint = c.textOnSecondary, modifier = Modifier.width(d.sizeIconXl)) // the label colour on the lime art, a text token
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
        }
    }
}

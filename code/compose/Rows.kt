// Equal design system · component code for Jetpack Compose. This file lives in the design system repository at
// code/compose/Rows.kt. Change it there: every other copy (the equal-ds plugin keeps one) is synced from it.
// Starter code built on the generated tokens: every `EqualTheme.*` name is a token in dist/ (Android resources in
// dist/android/<style>/res). code/README.md says what else it needs. A `// DS component:` line names the component a
// composable is the code for; scripts/code_index.py reads those lines into code/index.json.
//
// Rows · Equal DS "Lists, rows & cards", "Selection controls" (Toggle row) and "Chat timeline · Old UI".
// Spec: setting-row.json, settings-group.json, toggle-row.json, entry-card.json, timeline-message-equal-ai.json.
package `in`.equal.ds.kit

import `in`.equal.ds.EqualBrand
import `in`.equal.ds.EqualTheme
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.ColumnScope
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.heightIn
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.widthIn
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.selection.toggleable
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.ChevronRight
import androidx.compose.material.icons.filled.AutoAwesome
import androidx.compose.material.icons.outlined.Delete
import androidx.compose.material.icons.outlined.Notifications
import androidx.compose.material.icons.outlined.Shield
import androidx.compose.material3.HorizontalDivider
import androidx.compose.material3.Icon
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.geometry.Size
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.Outline
import androidx.compose.ui.graphics.Path
import androidx.compose.ui.graphics.Shape
import androidx.compose.ui.graphics.vector.ImageVector
import androidx.compose.ui.platform.LocalConfiguration
import androidx.compose.ui.semantics.Role
import androidx.compose.ui.semantics.clearAndSetSemantics
import androidx.compose.ui.semantics.heading
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.text.SpanStyle
import androidx.compose.ui.text.buildAnnotatedString
import androidx.compose.ui.text.withStyle
import androidx.compose.ui.tooling.preview.PreviewParameter
import androidx.compose.ui.tooling.preview.PreviewParameterProvider
import androidx.compose.ui.unit.Density
import androidx.compose.ui.unit.Dp
import androidx.compose.ui.unit.LayoutDirection
import androidx.compose.ui.unit.dp

// ── Setting row ──────────────────────────────────────────────────────────────────────────────────────────────

enum class SettingRowTone { Default, Destructive }

// DS component: Setting row
/**
 * Setting row (Equal AI SettingRowView). Only the chevron row ships. spacing.optical.10 above and below a 36 × 36 icon
 * slot, so the row is 56 high with or without an icon (the text block is at least 36 high); icon 24
 * (size.layout.row-icon, D23) with no tile, 12 to the text; title 16 SemiBold (iOS Callout emphasized → Android Title
 * Medium) in text/primary, optional detail rowDetail in text/secondary; chevron in a 16 frame in fill/strong (decoration,
 * not a text colour). Text is never faded by hand (D21). New badge: Tag · New after the title. Destructive: title
 * and icon in feedback/error (destructive text is a status colour, not the button/danger fill).
 */
@Composable
fun SettingRow(
    title: String,
    onClick: () -> Unit,
    modifier: Modifier = Modifier,
    detail: String? = null,
    icon: ImageVector? = null,
    tone: SettingRowTone = SettingRowTone.Default,
    newBadge: Boolean = false,
    newBadgeLabel: String = EqualKitStrings.TAG_NEW,
) {
    val c = EqualTheme.colors
    val d = EqualTheme.dimens
    val ink = if (tone == SettingRowTone.Destructive) c.feedbackError else c.textPrimary
    Row(
        modifier = modifier
            .fillMaxWidth()
            .minTapHeight()
            .clickable(role = Role.Button, onClick = onClick)
            .padding(vertical = d.spacingOptical10), // 10 above and below the 36 slot: a 56 row
        verticalAlignment = Alignment.CenterVertically,
        horizontalArrangement = Arrangement.spacedBy(d.spacingLayoutRowGap),
    ) {
        if (icon != null) {
            Box(Modifier.size(36.dp), contentAlignment = Alignment.Center) { // DS: no token (setting icon slot 36)
                Icon(icon, contentDescription = null, tint = ink, modifier = Modifier.size(d.sizeLayoutRowIcon)) // the label's token (D20)
            }
        }
        Column(
            Modifier.weight(1f).heightIn(min = 36.dp), // DS: no token (the row is 56 with or without an icon)
            verticalArrangement = Arrangement.spacedBy(d.spacingScaleXxs, Alignment.CenterVertically),
        ) {
            Row(verticalAlignment = Alignment.CenterVertically, horizontalArrangement = Arrangement.spacedBy(d.spacingScaleSmall)) {
                // 16 SemiBold: iOS Callout emphasized is the Material TitleMedium step of the Android scale.
                Text(title, style = EqualTheme.text.scaleAndroidTitleMedium, color = ink)
                if (newBadge) EqualTag(newBadgeLabel, type = EqualTagType.New)
            }
            if (detail != null) {
                Text(detail, style = EqualTheme.text.roleRowDetail, color = c.textSecondary)
            }
        }
        Box(Modifier.size(d.sizeIconSmall), contentAlignment = Alignment.Center) {
            Icon(Icons.Filled.ChevronRight, contentDescription = null, tint = c.fillStrong, modifier = Modifier.size(d.sizeIconSmall)) // decoration: fill/strong, not a text colour
        }
    }
}

// ── Settings group ───────────────────────────────────────────────────────────────────────────────────────────

// DS component: Settings group
/**
 * Settings group (Equal AI SettingsGroupCard). UPPERCASE header (sectionHeader as is, text/secondary),
 * 12 (spacing.layout.section-header-gap) above a card: bg/surface with a stroke/subtle edge, radius layout/card 16, padding 20 × 8 on the Settings root
 * (16 × 12 on detail screens: [detail] = true); rows have no fill and are split by a stroke.divider (0.5) line in
 * stroke/medium. Use [SettingsGroupDivider] between rows.
 */
@Composable
fun SettingsGroup(
    modifier: Modifier = Modifier,
    header: String? = null,
    detail: Boolean = false,
    content: @Composable ColumnScope.() -> Unit,
) {
    val c = EqualTheme.colors
    val d = EqualTheme.dimens
    Column(modifier.fillMaxWidth(), verticalArrangement = Arrangement.spacedBy(d.spacingLayoutSectionHeaderGap)) { // header 12 above the card (D23)
        if (header != null) {
            Text(
                header.uppercase(),
                style = EqualTheme.text.roleSectionHeader,
                color = c.textSecondary, // supporting text, never faded by hand (D21)
                modifier = Modifier.semantics { heading() },
            )
        }
        Column(
            Modifier
                .fillMaxWidth()
                .background(c.bgSurface, RoundedCornerShape(d.radiusLayoutCard))
                .border(d.strokeThin, c.strokeSubtle, RoundedCornerShape(d.radiusLayoutCard))
                .padding(
                    horizontal = if (detail) d.spacingScaleMedium else d.spacingScaleComfortable,
                    vertical = if (detail) d.spacingScaleCompact else d.spacingScaleSmall,
                ),
            content = content,
        )
    }
}

// DS helper: the divider between rows in Settings group
@Composable
fun SettingsGroupDivider() = HorizontalDivider(thickness = EqualTheme.dimens.strokeDivider, color = EqualTheme.colors.strokeMedium)

// ── Toggle row ───────────────────────────────────────────────────────────────────────────────────────────────

// DS component: Toggle row
/**
 * Toggle row. Title rowTitle, detail rowDetail in text/secondary 2 below it (spacing.scale.xxs), 12 above and below, 16 sides; a nested toggle
 * (Equal AI: DS toggle; Messages: native). No fill: a row takes the colour of what it sits on (D21). The whole row
 * toggles and reads as one switch.
 */
@Composable
fun ToggleRow(
    title: String,
    checked: Boolean,
    onCheckedChange: (Boolean) -> Unit,
    modifier: Modifier = Modifier,
    detail: String? = null,
    enabled: Boolean = true,
    type: EqualToggleType = if (LocalKitBrand.current == EqualBrand.EqualAi) EqualToggleType.Ds else EqualToggleType.Native,
) {
    val c = EqualTheme.colors
    val d = EqualTheme.dimens
    Row(
        modifier = modifier
            .fillMaxWidth()
            .toggleable(value = checked, enabled = enabled, role = Role.Switch, onValueChange = onCheckedChange)
            .padding(horizontal = d.spacingScaleMedium, vertical = d.spacingScaleCompact),
        verticalAlignment = Alignment.CenterVertically,
        horizontalArrangement = Arrangement.spacedBy(d.spacingScaleMedium),
    ) {
        Column(Modifier.weight(1f), verticalArrangement = Arrangement.spacedBy(d.spacingScaleXxs)) {
            Text(title, style = EqualTheme.text.roleRowTitle, color = c.textPrimary)
            if (detail != null) Text(detail, style = EqualTheme.text.roleRowDetail, color = c.textSecondary)
        }
        // The row owns the semantics (one switch for TalkBack); the nested toggle is cleared from the tree.
        Box(Modifier.clearAndSetSemantics { }) {
            EqualToggle(checked = checked, onCheckedChange = onCheckedChange, contentDescription = title, type = type, enabled = enabled)
        }
    }
}

// ── Entry card ───────────────────────────────────────────────────────────────────────────────────────────────

// DS component: Entry card
/**
 * Entry card (Equal AI DSEntryCard): a card that opens a feature. bg/surface with a stroke/subtle edge, radius
 * layout/card 16, padding 16, a 24 icon slot (glyph 20, text/action), 12 to the text; title 14 SemiBold and detail
 * both in text/secondary, as Figma draws them; chevron 12 in stroke/strong (no faded text, D21). No pressed state.
 */
@Composable
fun EntryCard(
    title: String,
    onClick: () -> Unit,
    modifier: Modifier = Modifier,
    detail: String? = null,
    icon: ImageVector? = null,
) {
    val c = EqualTheme.colors
    val d = EqualTheme.dimens
    val shape = RoundedCornerShape(d.radiusLayoutCard)
    Row(
        modifier = modifier
            .fillMaxWidth()
            .background(c.bgSurface, shape)
            .border(d.strokeThin, c.strokeSubtle, shape)
            .clickable(role = Role.Button, onClick = onClick)
            .padding(d.spacingLayoutCardPadding),
        verticalAlignment = Alignment.CenterVertically,
        horizontalArrangement = Arrangement.spacedBy(d.spacingLayoutRowGap),
    ) {
        if (icon != null) {
            Box(Modifier.size(d.sizeIconLarge), contentAlignment = Alignment.Center) {
                Icon(icon, contentDescription = null, tint = c.textAction, modifier = Modifier.size(d.sizeIconMedium))
            }
        }
        Column(Modifier.weight(1f), verticalArrangement = Arrangement.spacedBy(d.spacingLayoutRowTextGap)) {
            // 14 SemiBold, tracking -0.364: the Material TitleSmall step of the Android scale.
            Text(title, style = EqualTheme.text.scaleAndroidTitleSmall, color = c.textSecondary)
            if (detail != null) Text(detail, style = EqualTheme.text.roleRowDetail, color = c.textSecondary)
        }
        Icon(
            Icons.Filled.ChevronRight,
            contentDescription = null,
            tint = c.strokeStrong, // the chevron is decoration: stroke/strong
            modifier = Modifier.size(d.sizeIconXs),
        )
    }
}

// ── Timeline message ─────────────────────────────────────────────────────────────────────────────────────────

/** Speaker axis of Timeline message · Old UI. */
enum class TimelineSpeaker { Caller, EqualInCall, YouInCall, EqualAfterCall }

/** Run axis: the first bubble of a speaker's run carries the tail and the sender label. */
enum class TimelineRun { First, Rest }

/**
 * Bubble shape: radius 12 (continuous on iOS); the first bubble of a run gets a pointed tail in place of its top
 * corner on the sender's side: 10 out along the top edge to the tip, down to 8, a curve back to the edge at 16.
 * The tail draws outside the bounds (background is not clipped), as on iOS.
 */
private class TimelineBubbleShape(
    private val radius: Dp,
    private val tail: Boolean,
    private val tailOnEnd: Boolean,
) : Shape {
    override fun createOutline(size: Size, layoutDirection: LayoutDirection, density: Density): Outline {
        val r = with(density) { radius.toPx() }
        val out = with(density) { 10.dp.toPx() } // DS: no token (tail 10 out)
        val down = with(density) { 8.dp.toPx() } // DS: no token (tail down to 8)
        val back = with(density) { 16.dp.toPx() } // DS: no token (tail back at 16)
        val endSide = if (layoutDirection == LayoutDirection.Ltr) tailOnEnd else !tailOnEnd
        val w = size.width
        val h = size.height
        val p = Path()
        if (tail && !endSide) {
            p.moveTo(-out, 0f)
        } else {
            p.moveTo(r, 0f)
        }
        // top edge → top-right
        if (tail && endSide) {
            p.lineTo(w + out, 0f)
            p.lineTo(w + out * 0.4f, down) // DS: no token (tail curve shape)
            p.quadraticBezierTo(w, down + (back - down) * 0.5f, w, back) // DS: no token (tail curve shape)
        } else {
            p.lineTo(w - r, 0f)
            p.quadraticBezierTo(w, 0f, w, r)
        }
        p.lineTo(w, h - r)
        p.quadraticBezierTo(w, h, w - r, h)
        p.lineTo(r, h)
        p.quadraticBezierTo(0f, h, 0f, h - r)
        if (tail && !endSide) {
            p.lineTo(0f, back)
            p.quadraticBezierTo(0f, down + (back - down) * 0.5f, -out * 0.4f, down) // DS: no token (tail curve shape)
            p.lineTo(-out, 0f)
        } else {
            p.lineTo(0f, r)
            p.quadraticBezierTo(0f, 0f, r, 0f)
        }
        p.close()
        return Outline.Generic(p)
    }
}

// DS component: Timeline message · Old UI
/**
 * Timeline message · Old UI (ChatMessageRowView). Bubble padding 12, radius 12. First in a run: tail + sender label
 * (label role; "Equal AI" in sender-assistant, "You" in sender-user, the caller's name in sender-caller) 2 above
 * the text; later bubbles: no tail, no label, 4 apart. Text in timeline/message; time pinned bottom-trailing in
 * timeline/timestamp, with a hidden reserve (two figure spaces + the time in clear ink) on the last line.
 * In-call Equal AI and You: trailing, bubble-own, no avatar, max 0.80 of the screen width (314.4 at 393). Caller and
 * after-call Equal AI: leading 24 avatar + 12 gap, bubble-other, max 0.80 of the screen less the avatar and gap (278.4
 * at 393); the avatar column stays 24 wide on later bubbles.
 */
@Composable
fun TimelineMessage(
    text: String,
    time: String,
    speaker: TimelineSpeaker,
    modifier: Modifier = Modifier,
    run: TimelineRun = TimelineRun.First,
    callerName: String = EqualKitStrings.TIMELINE_CALLER,
    equalLabel: String = EqualKitStrings.TIMELINE_SPEAKER_EQUAL,
    youLabel: String = EqualKitStrings.TIMELINE_SPEAKER_YOU,
) {
    val c = EqualTheme.colors
    val d = EqualTheme.dimens
    val first = run == TimelineRun.First
    val trailing = speaker == TimelineSpeaker.EqualInCall || speaker == TimelineSpeaker.YouInCall
    val (label, labelColor) = when (speaker) {
        TimelineSpeaker.Caller -> callerName to c.componentTimelineSenderCaller
        TimelineSpeaker.YouInCall -> youLabel to c.componentTimelineSenderUser
        TimelineSpeaker.EqualInCall, TimelineSpeaker.EqualAfterCall -> equalLabel to c.componentTimelineSenderAssistant
    }
    val bubbleColor = if (trailing) c.componentTimelineBubbleOwn else c.componentTimelineBubbleOther
    val radius = 12.dp // DS: no token (timeline bubble radius 12)
    val shape = TimelineBubbleShape(radius, tail = first, tailOnEnd = trailing)
    val timeStyle = EqualTheme.text.roleCaption
    val body = buildAnnotatedString {
        append(text)
        // Hidden reserve so the time never overlaps the last word.
        withStyle(SpanStyle(color = Color.Transparent, fontSize = timeStyle.fontSize)) { append("  $time") }
    }

    // 0.80 of the screen width, not of the padded row; led bubbles give up the 24 avatar and the 12 gap.
    val screenWidth = LocalConfiguration.current.screenWidthDp.dp
    val maxBubble = if (trailing) screenWidth * 0.80f else screenWidth * 0.80f - d.sizeAvatarXs - d.spacingScaleCompact // DS: no token (0.80 of the screen)
    Box(modifier.fillMaxWidth().padding(top = if (first) d.spacingOptical14 else d.spacingScaleXs)) {
        Row(
            Modifier.fillMaxWidth().semantics(mergeDescendants = true) {},
            horizontalArrangement = if (trailing) Arrangement.End else Arrangement.Start,
            verticalAlignment = Alignment.Top,
        ) {
            if (!trailing) {
                Box(Modifier.width(d.sizeAvatarXs)) {
                    if (first) {
                        if (speaker == TimelineSpeaker.EqualAfterCall) {
                            EqualAvatar(equalLabel, size = d.sizeAvatarXs, equalMark = true, equalLabel = equalLabel)
                        } else {
                            Box(Modifier.size(d.sizeAvatarXs).background(c.componentTimelineAvatarGround, CircleShape), contentAlignment = Alignment.Center) {
                                Text(initialsFor(callerName).take(1), style = EqualTheme.text.roleMicro, color = c.textSecondary)
                            }
                        }
                    }
                }
                Spacer(Modifier.width(d.spacingScaleCompact))
            }
            Box(
                Modifier
                    .widthIn(max = maxBubble)
                    .background(bubbleColor, shape)
                    .padding(d.spacingScaleCompact),
            ) {
                Column(verticalArrangement = Arrangement.spacedBy(d.spacingScaleXxs)) {
                    if (first) Text(label, style = EqualTheme.text.roleLabel, color = labelColor)
                    Text(body, style = EqualTheme.text.roleRowBody, color = c.componentTimelineMessage)
                }
                Text(time, style = timeStyle, color = c.componentTimelineTimestamp, modifier = Modifier.align(Alignment.BottomEnd))
            }
        }
    }
}

// ── Previews ─────────────────────────────────────────────────────────────────────────────────────────────────

class SettingToneProvider : PreviewParameterProvider<SettingRowTone> {
    override val values = SettingRowTone.entries.asSequence()
}

@KitPreviews
@Composable
private fun SettingsGroupPreview(@PreviewParameter(SettingToneProvider::class) tone: SettingRowTone) {
    KitPreviewSurface {
        SettingsGroup(header = "Preferences") {
            SettingRow("Notifications", {}, icon = Icons.Outlined.Notifications, detail = "Calls, reminders and summaries", tone = tone)
            SettingsGroupDivider()
            SettingRow("AI personalisation", {}, icon = Icons.Filled.AutoAwesome, newBadge = true, tone = tone)
            SettingsGroupDivider()
            SettingRow("Delete account", {}, icon = Icons.Outlined.Delete, tone = SettingRowTone.Destructive)
        }
    }
}

@KitPreviews
@Composable
private fun ToggleRowPreview(@PreviewParameter(BoolProvider::class) on: Boolean) {
    KitPreviewSurface {
        Column {
            ToggleRow("Read receipts", on, {}, detail = "Let people see when you've read their messages")
            ToggleRow("Read receipts", on, {}, detail = "Disabled", enabled = false, type = EqualToggleType.Settings)
        }
    }
}

@KitPreviews
@Composable
private fun EntryCardPreview() {
    KitPreviewSurface {
        Column(verticalArrangement = Arrangement.spacedBy(EqualTheme.dimens.spacingLayoutCardSpacing)) {
            EntryCard("Ask Equal anything", {}, detail = "Calls, bills and reminders in one place", icon = Icons.Filled.AutoAwesome)
            EntryCard("Privacy", {}, icon = Icons.Outlined.Shield)
        }
    }
}

class SpeakerProvider : PreviewParameterProvider<TimelineSpeaker> {
    override val values = TimelineSpeaker.entries.asSequence()
}

@KitPreviews
@Composable
private fun TimelineMessagePreview(@PreviewParameter(SpeakerProvider::class) speaker: TimelineSpeaker) {
    KitPreviewSurface {
        Column(Modifier.background(EqualTheme.colors.componentTimelineSurface)) {
            TimelineMessage("Hi, this is Ravi from the courier. I'm outside your building.", "3:31 PM", speaker, run = TimelineRun.First, callerName = "Ravi")
            TimelineMessage("Can you come down?", "3:31 PM", speaker, run = TimelineRun.Rest, callerName = "Ravi")
        }
    }
}

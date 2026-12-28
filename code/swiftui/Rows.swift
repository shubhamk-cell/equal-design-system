//  Equal design system · component code for SwiftUI. This file lives in the design system repository at
//  code/swiftui/Rows.swift. Change it there: every other copy (the equal-ds plugin keeps one) is synced from it.
//  Starter code built on the generated tokens: every `EqualTokens.*` name is in dist/ios/<Style>/EqualTokens.swift.
//  code/README.md says what else it needs. A `// DS component:` line names the component a view is the code for;
//  scripts/code_index.py reads those lines into code/index.json.
//
//  Rows.swift · equal-ds SwiftUI reference kit
//
//  Lists, rows & cards: Setting row, Settings group, Toggle row, Entry card; Chat timeline: Timeline message.
//  Values are `EqualTokens.*`; literals carry `// DS: no token`.

import SwiftUI

// MARK: - Setting row

// DS component: Setting row
/// Setting row · Equal AI SettingRowView. Chevron row only. spacing.optical.10 (10) above and below a 36 × 36 icon
/// slot inside the group card, so the row is 56 high with or without an icon (the text block is at least 36 high); an
/// SF icon at 24 (size.layout.row-icon, D23) in the slot (no tile), 12 to the text; title 16 SemiBold (iOS Callout
/// emphasized) in text.primary; optional detail roleRowDetail in text.secondary; chevron 16 (size.icon.small) in
/// text.secondary (D35). New badge: Tag · New after the title. Destructive: title and icon in feedback.error. No faded text (D21).
public struct SettingRow: View {
    public enum Tone: Sendable { case `default`, destructive }

    let title: String
    var detail: String?
    var icon: DSIcon?
    var tone: Tone
    var showsNewBadge: Bool
    var newBadgeLabel: String
    let action: () -> Void

    @ScaledMetric(relativeTo: .callout) private var iconGlyph = EqualTokens.Size.layoutRowIcon
    @ScaledMetric(relativeTo: .callout) private var iconSlot: CGFloat = 36 // DS: no token (36 slot)
    @ScaledMetric(relativeTo: .callout) private var chevron = EqualTokens.Size.iconSmall

    public init(_ title: String, detail: String? = nil, icon: DSIcon? = nil, tone: Tone = .default,
                showsNewBadge: Bool = false, newBadgeLabel: String = EqualKitStrings.newTag, action: @escaping () -> Void) {
        self.title = title; self.detail = detail; self.icon = icon; self.tone = tone
        self.showsNewBadge = showsNewBadge; self.newBadgeLabel = newBadgeLabel; self.action = action
    }

    private var ink: Color {
        tone == .destructive ? EqualTokens.Color.feedbackError : EqualTokens.Color.textPrimary
    }

    public var body: some View {
        Button(action: action) {
            HStack(spacing: EqualTokens.Spacing.layoutRowGap) {
                if let icon {
                    Image(dsIcon: icon)
                        .resizable().scaledToFit().frame(width: iconGlyph, height: iconGlyph)
                        .foregroundStyle(ink)
                        .frame(width: iconSlot, height: iconSlot)
                        .accessibilityHidden(true)
                }
                VStack(alignment: .leading, spacing: EqualTokens.Spacing.scaleXxs) {
                    HStack(spacing: EqualTokens.Spacing.scaleSmall) {
                        Text(title)
                            .equalTextStyle(EqualTokens.Text.scaleIosCalloutEmphasized)
                            .foregroundStyle(ink)
                        if showsNewBadge { EqualTag(newBadgeLabel, kind: .new) }
                    }
                    if let detail {
                        Text(detail)
                            .equalTextStyle(EqualTokens.Text.roleRowDetail)
                            .foregroundStyle(EqualTokens.Color.textSecondary)
                    }
                }
                .frame(minHeight: iconSlot) // the row is 56 with or without an icon
                Spacer(minLength: EqualTokens.Spacing.scaleSmall)
                Image(dsIcon: .chevronForward)
                    .resizable().scaledToFit().frame(width: chevron, height: chevron)
                    .foregroundStyle(EqualTokens.Color.textSecondary) // an icon takes a text colour (D35)
                    .accessibilityHidden(true)
            }
            .padding(.vertical, EqualTokens.Spacing.optical10)
            .frame(minHeight: EqualTokens.Size.controlMinTapTarget)
            .contentShape(Rectangle())
        }
        .buttonStyle(PressFade())
        .accessibilityElement(children: .combine)
        .accessibilityAddTraits(.isButton)
    }
}

// MARK: - Settings group

// DS component: Settings group
/// Settings group · Equal AI SettingsGroupCard. An UPPERCASE header (the sectionHeader role as is, text.secondary),
/// 12 (spacing.layout.section-header-gap) above a card: bg.surface with a stroke.subtle edge, radius 16, padding 20 × 8 on the Settings root (16 × 12 on
/// detail screens), rows split by a stroke.divider (0.5) line in stroke.medium.
public struct SettingsGroup<Content: View>: View {
    public enum Density: Sendable { case root, detail }

    var header: String?
    var density: Density
    let content: Content

    public init(header: String? = nil, density: Density = .root, @ViewBuilder content: () -> Content) {
        self.header = header; self.density = density; self.content = content()
    }

    public var body: some View {
        VStack(alignment: .leading, spacing: EqualTokens.Spacing.layoutSectionHeaderGap) {
            if let header {
                Text(header)
                    .textCase(.uppercase)
                    .equalTextStyle(EqualTokens.Text.roleSectionHeader)
                    .foregroundStyle(EqualTokens.Color.textSecondary)
                    .accessibilityAddTraits(.isHeader)
            }
            rows
                .padding(.horizontal, density == .root ? EqualTokens.Spacing.scaleComfortable : EqualTokens.Spacing.scaleMedium)
                .padding(.vertical, density == .root ? EqualTokens.Spacing.scaleSmall : EqualTokens.Spacing.scaleCompact)
                .background(EqualTokens.Color.bgSurface,
                            in: RoundedRectangle(cornerRadius: EqualTokens.Radius.layoutCard, style: .continuous))
                .overlay(RoundedRectangle(cornerRadius: EqualTokens.Radius.layoutCard, style: .continuous)
                    .strokeBorder(EqualTokens.Color.strokeSubtle, lineWidth: EqualTokens.Stroke.border))
        }
    }

    @ViewBuilder private var rows: some View {
        if #available(iOS 18.0, *) {
            VStack(spacing: 0) {
                Group(subviews: content) { subviews in
                    ForEach(subviews) { subview in
                        if subview.id != subviews.first?.id { SettingsGroupDivider() }
                        subview
                    }
                }
            }
        } else {
            // iOS 17: place SettingsGroupDivider() between rows yourself.
            VStack(spacing: 0) { content }
        }
    }
}

// DS helper: the divider between rows in Settings group
/// The stroke.divider (0.5 pt) stroke.medium line between rows in a Settings group.
public struct SettingsGroupDivider: View {
    public init() {}
    public var body: some View {
        Rectangle().fill(EqualTokens.Color.strokeMedium).frame(height: EqualTokens.Stroke.divider).accessibilityHidden(true)
    }
}

// MARK: - Toggle row

// DS component: Toggle row
/// Toggle row. Title rowTitle, detail rowDetail in text.secondary 2 (spacing.scale.xxs) under it, 12 above and below, 16 sides; the switch is a nested
/// Toggle (DS toggle in Equal AI, the native switch in Messages). No fill: a row takes the colour of what it sits on
/// (D21), usually a Settings group.
public struct ToggleRow: View {
    let title: String
    var detail: String?
    @Binding var isOn: Bool
    var control: EqualToggleType

    public init(_ title: String, detail: String? = nil, isOn: Binding<Bool>, control: EqualToggleType = .ds) {
        self.title = title; self.detail = detail; self._isOn = isOn; self.control = control
    }

    public var body: some View {
        HStack(spacing: EqualTokens.Spacing.layoutRowGap) {
            VStack(alignment: .leading, spacing: EqualTokens.Spacing.scaleXxs) {
                Text(title).equalTextStyle(EqualTokens.Text.roleRowTitle).foregroundStyle(EqualTokens.Color.textPrimary)
                if let detail {
                    Text(detail).equalTextStyle(EqualTokens.Text.roleRowDetail).foregroundStyle(EqualTokens.Color.textSecondary)
                }
            }
            Spacer(minLength: EqualTokens.Spacing.scaleSmall)
            EqualToggle(title, isOn: $isOn, type: control)
        }
        .padding(.vertical, EqualTokens.Spacing.scaleCompact)
        .padding(.horizontal, EqualTokens.Spacing.scaleMedium)
        .accessibilityElement(children: .combine)
    }
}

// MARK: - Entry card

// DS component: Entry card
/// Entry card · Equal AI DSEntryCard. bg.surface with a stroke.subtle edge, radius 16, padding 16, a 24 icon slot
/// (glyph 20) in text.action, 12 to the text; title 14 SemiBold (tracking -0.364) in text.secondary, detail Caption 12 in
/// text.secondary; chevron 12 in text.secondary (D35). No faded text (D21). No pressed state (plain button).
public struct EntryCard: View {
    let title: String
    var detail: String?
    var icon: DSIcon?
    let action: () -> Void

    @ScaledMetric(relativeTo: .subheadline) private var glyph = EqualTokens.Size.iconMedium
    @ScaledMetric(relativeTo: .subheadline) private var slot = EqualTokens.Size.iconLarge

    public init(_ title: String, detail: String? = nil, icon: DSIcon? = nil, action: @escaping () -> Void) {
        self.title = title; self.detail = detail; self.icon = icon; self.action = action
    }

    public var body: some View {
        Button(action: action) {
            HStack(spacing: EqualTokens.Spacing.layoutRowGap) {
                if let icon {
                    Image(dsIcon: icon).font(.system(size: glyph)).foregroundStyle(EqualTokens.Color.textAction)
                        .frame(width: slot, height: slot).accessibilityHidden(true)
                }
                VStack(alignment: .leading, spacing: EqualTokens.Spacing.layoutRowTextGap) {
                    Text(title)
                        .equalTextStyle(EqualTokens.Text.roleRowTitle.with(fontSize: 14, tracking: -0.364)) // DS: no token (title 14 / -0.364)
                        .foregroundStyle(EqualTokens.Color.textSecondary)
                    if let detail {
                        Text(detail).equalTextStyle(EqualTokens.Text.roleRowDetail)
                            .foregroundStyle(EqualTokens.Color.textSecondary)
                    }
                }
                .frame(maxWidth: .infinity, alignment: .leading)
                Image(dsIcon: .chevronForward)
                    .font(.system(size: EqualTokens.Size.iconXs, weight: .semibold))
                    .foregroundStyle(EqualTokens.Color.textSecondary) // an icon takes a text colour (D35)
                    .accessibilityHidden(true)
            }
            .padding(EqualTokens.Spacing.layoutCardPadding)
            .background(EqualTokens.Color.bgSurface,
                        in: RoundedRectangle(cornerRadius: EqualTokens.Radius.layoutCard, style: .continuous))
            .overlay(RoundedRectangle(cornerRadius: EqualTokens.Radius.layoutCard, style: .continuous)
                .strokeBorder(EqualTokens.Color.strokeSubtle, lineWidth: EqualTokens.Stroke.border))
            .contentShape(RoundedRectangle(cornerRadius: EqualTokens.Radius.layoutCard, style: .continuous))
        }
        .buttonStyle(.plain)
        .accessibilityElement(children: .combine)
        .accessibilityAddTraits(.isButton)
    }
}

// MARK: - Timeline message

// DS component: Timeline message · Old UI
/// Timeline message · Old UI ChatMessageRowView + ChatTimelineRowView.
///
/// Bubble: padding 12, radius 12 (continuous). The first bubble of a speaker's run gets a pointed tail in place of its
/// top corner on the sender's side (10 out, down to 8, a curve back to the edge at 16) and its sender label (Caption 1
/// semibold) 2 above the text. Later bubbles in a run: no tail, no label, 4 apart (`TimelineMessage.runSpacing`).
/// Text: Subheadline in timeline.message. Time: Caption 2 in timeline.timestamp pinned bottom-trailing 12 in; the last
/// line keeps room for it (two figure spaces + the time in clear ink).
/// During a call, Equal AI's and your lines sit trailing in timeline.bubble-own with no avatar (max 0.80 of the
/// screen); the caller's lines and everything after the call lead with a 24 avatar and a 12 gap.
public struct TimelineMessage: View {
    public enum Speaker: String, CaseIterable, Sendable { case caller, equalInCall, youInCall, equalAfterCall }
    public enum Run: Sendable { case first, rest }

    /// Gap between bubbles in one speaker's run.
    public static let runSpacing = EqualTokens.Spacing.scaleXs

    let text: String
    let time: String
    var speaker: Speaker
    var run: Run
    var callerName: String
    var callerPhoto: Image?
    var equalLabel: String
    var youLabel: String

    public init(_ text: String, time: String, speaker: Speaker, run: Run = .first, callerName: String = EqualKitStrings.caller,
                callerPhoto: Image? = nil, equalLabel: String = EqualKitStrings.speakerEqual,
                youLabel: String = EqualKitStrings.speakerYou) {
        self.text = text; self.time = time; self.speaker = speaker; self.run = run
        self.callerName = callerName; self.callerPhoto = callerPhoto; self.equalLabel = equalLabel; self.youLabel = youLabel
    }

    private var isOwn: Bool { speaker == .equalInCall || speaker == .youInCall }

    private var senderLabel: String {
        switch speaker {
        case .caller: return callerName
        case .equalInCall, .equalAfterCall: return equalLabel
        case .youInCall: return youLabel
        }
    }

    private var senderColor: Color {
        switch speaker {
        case .caller: return EqualTokens.Color.componentTimelineSenderCaller
        case .equalInCall, .equalAfterCall: return EqualTokens.Color.componentTimelineSenderAssistant
        case .youInCall: return EqualTokens.Color.componentTimelineSenderUser
        }
    }

    /// 0.80 of the 393 screen (314.4) for own lines; minus the 24 avatar + 12 gap (278.4) for led lines.
    private var maxBubbleWidth: CGFloat {
        let own = EqualTokens.Platform.screenWidth * 0.8 // DS: no token (0.80 of the screen)
        return isOwn ? own : own - EqualTokens.Size.avatarXs - EqualTokens.Spacing.scaleCompact
    }

    private var bubble: some View {
        let messageStyle = EqualTokens.Text.scaleIosSubheadRegular
        let timeStyle = EqualTokens.Text.scaleIosCaption2Regular
        let reserve = "\u{2007}\u{2007}" + time
        return VStack(alignment: .leading, spacing: EqualTokens.Spacing.scaleXxs) {
            if run == .first {
                Text(senderLabel)
                    .equalTextStyle(EqualTokens.Text.scaleIosCaption1Emphasized)
                    .foregroundStyle(senderColor)
            }
            (Text(text).font(messageStyle.kitFont).foregroundColor(EqualTokens.Color.componentTimelineMessage)
             + Text(reserve).font(timeStyle.kitFont).foregroundColor(.clear))
                .tracking(messageStyle.tracking)
        }
        .padding(EqualTokens.Spacing.scaleCompact)
        .overlay(alignment: .bottomTrailing) {
            Text(time)
                .equalTextStyle(timeStyle)
                .foregroundStyle(EqualTokens.Color.componentTimelineTimestamp)
                .padding(EqualTokens.Spacing.scaleCompact)
        }
        .background(
            TimelineBubbleShape(tail: run == .first ? (isOwn ? .trailing : .leading) : nil)
                .fill(isOwn ? EqualTokens.Color.componentTimelineBubbleOwn : EqualTokens.Color.componentTimelineBubbleOther)
        )
        .frame(maxWidth: maxBubbleWidth, alignment: .leading)
    }

    @ViewBuilder private var avatar: some View {
        let d = EqualTokens.Size.avatarXs
        if run == .first {
            if speaker == .equalAfterCall {
                EqualAvatar(.equalMark, size: .s24)
            } else if let callerPhoto {
                callerPhoto.resizable().scaledToFill().frame(width: d, height: d).clipShape(Circle())
            } else {
                Circle().fill(EqualTokens.Color.componentTimelineAvatarGround).frame(width: d, height: d)
                    .overlay { Image(dsIcon: .person).font(.system(size: EqualTokens.Size.iconXs))
                        .foregroundStyle(EqualTokens.Color.componentTimelineTimestamp) }
            }
        } else {
            Color.clear.frame(width: d, height: d) // the column stays 24 wide
        }
    }

    public var body: some View {
        HStack(alignment: .top, spacing: EqualTokens.Spacing.scaleCompact) {
            if isOwn {
                Spacer(minLength: 0)
                bubble
            } else {
                avatar.accessibilityHidden(true)
                bubble
                Spacer(minLength: 0)
            }
        }
        .accessibilityElement(children: .ignore)
        .accessibilityLabel(EqualKitStrings.timelineMessage(sender: senderLabel, text: text))
        .accessibilityValue(time)
    }
}

// DS helper: the bubble shape of Timeline message · Old UI
/// A 12-radius bubble whose top corner on one side becomes a pointed tail: from the top edge out 10 to the tip, then a
/// curve back to the side edge at 16 (through 8).
public struct TimelineBubbleShape: Shape {
    public enum Side: Sendable { case leading, trailing }
    var tail: Side?

    public init(tail: Side?) { self.tail = tail }

    public func path(in rect: CGRect) -> Path {
        let r = EqualTokens.Radius.layoutPill // 12, the bubble radius
        let out: CGFloat = 10 // DS: no token (tail 10 out)
        let mid: CGFloat = EqualTokens.Spacing.scaleSmall // tail passes 8 down
        let back: CGFloat = EqualTokens.Spacing.scaleMedium // and meets the edge at 16
        var p = Path()
        let (minX, maxX, minY, maxY) = (rect.minX, rect.maxX, rect.minY, rect.maxY)

        // Top-left
        if tail == .leading {
            p.move(to: CGPoint(x: minX - out, y: minY))
        } else {
            p.move(to: CGPoint(x: minX, y: minY + r))
            p.addArc(center: CGPoint(x: minX + r, y: minY + r), radius: r, startAngle: .degrees(180), endAngle: .degrees(270), clockwise: false)
        }
        // Top edge → top-right
        if tail == .trailing {
            p.addLine(to: CGPoint(x: maxX + out, y: minY))
            p.addQuadCurve(to: CGPoint(x: maxX, y: minY + back), control: CGPoint(x: maxX, y: minY + mid))
        } else {
            p.addLine(to: CGPoint(x: maxX - r, y: minY))
            p.addArc(center: CGPoint(x: maxX - r, y: minY + r), radius: r, startAngle: .degrees(270), endAngle: .degrees(0), clockwise: false)
        }
        // Right edge → bottom-right
        p.addLine(to: CGPoint(x: maxX, y: maxY - r))
        p.addArc(center: CGPoint(x: maxX - r, y: maxY - r), radius: r, startAngle: .degrees(0), endAngle: .degrees(90), clockwise: false)
        // Bottom edge → bottom-left
        p.addLine(to: CGPoint(x: minX + r, y: maxY))
        p.addArc(center: CGPoint(x: minX + r, y: maxY - r), radius: r, startAngle: .degrees(90), endAngle: .degrees(180), clockwise: false)
        // Left edge back up
        if tail == .leading {
            p.addLine(to: CGPoint(x: minX, y: minY + back))
            p.addQuadCurve(to: CGPoint(x: minX - out, y: minY), control: CGPoint(x: minX, y: minY + mid))
        }
        p.closeSubpath()
        return p
    }
}

// MARK: - Previews

#Preview("Setting row · default / destructive / detail / new") {
    SettingsGroup(header: "Preferences") {
        SettingRow("Notifications", icon: .bell) {}
        SettingRow("Language", detail: "Calls, reminders and summaries", icon: .globe, showsNewBadge: true) {}
        SettingRow("Delete account", icon: .delete, tone: .destructive) {}
    }
    .padding(EqualTokens.Spacing.layoutScreenMargin)
    .frame(maxHeight: .infinity)
    .background(EqualTokens.Color.bgPrimary)
}

#Preview("Settings group · detail density · dark") {
    SettingsGroup(header: "Account", density: .detail) {
        SettingRow("Account & data", icon: .shield) {}
        SettingRow("Log out", icon: .logout) {}
    }
    .padding(EqualTokens.Spacing.layoutScreenMargin)
    .frame(maxHeight: .infinity)
    .background(EqualTokens.Color.bgPrimary)
    .preferredColorScheme(.dark)
}

#Preview("Toggle row · DS / native") {
    VStack(spacing: EqualTokens.Spacing.scaleSmall) {
        ToggleRow("WhatsApp updates", detail: "Get call summaries on WhatsApp", isOn: .constant(true))
        ToggleRow("Read receipts", detail: "Let people see when you've read their messages", isOn: .constant(false), control: .native)
    }
    .background(EqualTokens.Color.bgPrimary)
}

#Preview("Entry card") {
    VStack(spacing: EqualTokens.Spacing.layoutCardSpacing) {
        EntryCard("Ask Equal anything", detail: "Calls, bills and reminders in one place", icon: .sparkles) {}
        EntryCard("Instructions", icon: .edit) {}
    }
    .padding(EqualTokens.Spacing.layoutScreenMargin)
    .background(EqualTokens.Color.bgPrimary)
}

#Preview("Timeline message · speakers × runs") {
    ScrollView {
        VStack(spacing: EqualTokens.Spacing.layoutBubbleTurnGap) {
            VStack(spacing: TimelineMessage.runSpacing) {
                TimelineMessage("Hello, is this Asha?", time: "3:31 PM", speaker: .caller, callerName: "Courier")
                TimelineMessage("I have a parcel for her.", time: "3:31 PM", speaker: .caller, run: .rest, callerName: "Courier")
            }
            TimelineMessage("She can't take the call. Can I take a message?", time: "3:32 PM", speaker: .equalInCall)
            TimelineMessage("Leave it with the guard, please.", time: "3:32 PM", speaker: .youInCall)
            TimelineMessage("Done. The courier will leave it at the gate.", time: "3:34 PM", speaker: .equalAfterCall)
        }
        .padding(EqualTokens.Spacing.layoutScreenMargin)
    }
    .background(EqualTokens.Color.componentTimelineSurface)
}

#Preview("Timeline message · dark") {
    VStack(spacing: EqualTokens.Spacing.layoutBubbleTurnGap) {
        TimelineMessage("Hello, is this Asha?", time: "3:31 PM", speaker: .caller)
        TimelineMessage("Yes, go ahead.", time: "3:31 PM", speaker: .equalInCall)
    }
    .padding(EqualTokens.Spacing.layoutScreenMargin)
    .background(EqualTokens.Color.componentTimelineSurface)
    .preferredColorScheme(.dark)
}

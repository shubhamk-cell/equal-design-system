//  Equal design system · component code for SwiftUI. This file lives in the design system repository at
//  code/swiftui/Controls.swift. Change it there: every other copy (the equal-ds plugin keeps one) is synced from it.
//  Starter code built on the generated tokens: every `EqualTokens.*` name is in dist/ios/<Style>/EqualTokens.swift.
//  code/README.md says what else it needs. A `// DS component:` line names the component a view is the code for;
//  scripts/code_index.py reads those lines into code/index.json.
//
//  Controls.swift · equal-ds SwiftUI reference kit
//
//  Selection controls (Toggle, Checkbox, Radio), Text field, the Chip family (Filter chip, Action chip, Badge,
//  Tag) and Avatar. Values are `EqualTokens.*`; literals carry `// DS: no token`.

import SwiftUI

// MARK: - Toggle

/// Toggle spec "Type" axis.
public enum EqualToggleType: String, CaseIterable, Sendable {
    /// Equal AI DSToggle: 58 × 34, thumb 26 inset 4, track the same on and off, thumb button.primary when on.
    /// No disabled styling (the DS has no Disabled variant for it).
    case ds
    /// Equal AI SettingsToggleStyle: 44 × 24, track button.primary on / toggle.track off, white 20 thumb inset 2,
    /// 50% when disabled.
    case settings
    /// Messages EqualSwitch: the system switch tinted button.primary.
    case native
}

// DS component: Toggle
/// A toggle with a real `Toggle` underneath, so VoiceOver reads it as a switch with its on/off value.
public struct EqualToggle: View {
    let title: String
    @Binding var isOn: Bool
    var type: EqualToggleType
    /// DS toggle only: the `.mute` bell glyphs on the thumb (call preferences).
    var glyphs: (on: DSIcon, off: DSIcon)?
    var labelHidden: Bool

    public init(_ title: String, isOn: Binding<Bool>, type: EqualToggleType = .ds,
                glyphs: (on: DSIcon, off: DSIcon)? = nil, labelHidden: Bool = true) {
        self.title = title; self._isOn = isOn; self.type = type; self.glyphs = glyphs; self.labelHidden = labelHidden
    }

    public var body: some View {
        Group {
            switch type {
            case .native:
                // The tint is the switch's on-track fill, an area, so it is button.primary (D21: family matches the job).
                Toggle(title, isOn: $isOn).tint(EqualTokens.Color.buttonPrimary)
            case .ds:
                Toggle(title, isOn: $isOn).toggleStyle(DSToggleStyle(glyphs: glyphs))
            case .settings:
                Toggle(title, isOn: $isOn).toggleStyle(SettingsToggleStyle())
            }
        }
        .modifier(HideLabel(hidden: labelHidden))
    }

    private struct HideLabel: ViewModifier {
        let hidden: Bool
        func body(content: Content) -> some View {
            if hidden { content.labelsHidden() } else { content }
        }
    }
}

// DS component: Toggle
/// Equal AI DSToggle.
public struct DSToggleStyle: ToggleStyle {
    var glyphs: (on: DSIcon, off: DSIcon)?
    @Environment(\.accessibilityReduceMotion) private var reduceMotion

    public init(glyphs: (on: DSIcon, off: DSIcon)? = nil) { self.glyphs = glyphs }

    private let trackWidth: CGFloat = 58 // DS: no token (DS toggle 58 × 34)
    private let trackHeight: CGFloat = 34 // DS: no token
    private let thumb: CGFloat = 26 // DS: no token (thumb 26)

    public func makeBody(configuration: Configuration) -> some View {
        HStack {
            configuration.label
            Spacer(minLength: EqualTokens.Spacing.scaleSmall)
            Capsule(style: .continuous)
                .fill(EqualTokens.Color.componentToggleTrack)
                .frame(width: trackWidth, height: trackHeight)
                .overlay(alignment: configuration.isOn ? .trailing : .leading) {
                    Circle()
                        .fill(configuration.isOn ? EqualTokens.Color.buttonPrimary : EqualTokens.Color.componentToggleThumbOff)
                        .frame(width: thumb, height: thumb)
                        .overlay {
                            if let glyphs {
                                Image(dsIcon: configuration.isOn ? glyphs.on : glyphs.off)
                                    .font(.system(size: EqualTokens.Size.iconXs, weight: .semibold))
                                    .foregroundStyle(configuration.isOn ? EqualTokens.Color.componentToggleGlyphOn
                                                                        : EqualTokens.Color.componentToggleGlyphOff)
                            }
                        }
                        .equalShadow(EqualTokens.Elevation.thumb)
                        .padding(EqualTokens.Spacing.scaleXs)
                }
                .animation(reduceMotion ? .easeInOut(duration: EqualTokens.Motion.durationFast)
                                        : .spring(response: EqualTokens.Motion.springSnappyResponse),
                           value: configuration.isOn)
        }
        .frame(minHeight: EqualTokens.Size.controlMinTapTarget)
        .contentShape(Rectangle())
        .onTapGesture { configuration.isOn.toggle() }
        .accessibilityElement(children: .combine)
        .accessibilityAction { configuration.isOn.toggle() }
        .accessibilityAddTraits(.isToggle)
        .accessibilityValue(configuration.isOn ? Text(EqualKitStrings.on) : Text(EqualKitStrings.off))
    }
}

// DS component: Toggle
/// Equal AI SettingsToggleStyle.
public struct SettingsToggleStyle: ToggleStyle {
    @Environment(\.isEnabled) private var isEnabled
    @Environment(\.accessibilityReduceMotion) private var reduceMotion

    public init() {}

    private let trackWidth: CGFloat = 44 // DS: no token (Settings toggle 44 × 24)
    private let trackHeight: CGFloat = 24 // DS: no token
    private let thumb: CGFloat = 20 // DS: no token (white 20 thumb)

    public func makeBody(configuration: Configuration) -> some View {
        HStack {
            configuration.label
            Spacer(minLength: EqualTokens.Spacing.scaleSmall)
            Capsule(style: .continuous)
                .fill(configuration.isOn ? EqualTokens.Color.buttonPrimary : EqualTokens.Color.componentToggleTrack)
                .frame(width: trackWidth, height: trackHeight)
                .overlay(alignment: configuration.isOn ? .trailing : .leading) {
                    Circle().fill(EqualTokens.Color.brandWhite)
                        .frame(width: thumb, height: thumb)
                        .equalShadow(EqualTokens.Elevation.thumb)
                        .padding(EqualTokens.Spacing.scaleXxs)
                }
                .opacity(isEnabled ? EqualTokens.Opacity.full : 0.5) // DS: no token (50% when disabled)
                .animation(reduceMotion ? .easeInOut(duration: EqualTokens.Motion.durationFast)
                                        : .spring(response: EqualTokens.Motion.springSnappyResponse),
                           value: configuration.isOn)
        }
        .frame(minHeight: EqualTokens.Size.controlMinTapTarget)
        .contentShape(Rectangle())
        .onTapGesture { if isEnabled { configuration.isOn.toggle() } }
        .accessibilityElement(children: .combine)
        .accessibilityAction { if isEnabled { configuration.isOn.toggle() } }
        .accessibilityAddTraits(.isToggle)
        .accessibilityValue(configuration.isOn ? Text(EqualKitStrings.on) : Text(EqualKitStrings.off))
    }
}

// MARK: - Checkbox

// DS component: Checkbox
/// Checkbox. Square (Equal AI DSSelectionCheckbox): 18, radius 4, stroke 2 in selection.edge; checked fills
/// button.primary with a check at 0.55 of the size. Square ink (Messages+revamp): 20, radius 4, stroke 1.5 selection.edge;
/// checked bg.inverse with a 16 text.on-inverse check (the ink pair, D21).
public struct EqualCheckbox: View {
    public enum Style: String, CaseIterable, Sendable { case square, squareInk }

    let label: String
    @Binding var isChecked: Bool
    var style: Style
    var showsLabel: Bool

    public init(_ label: String, isChecked: Binding<Bool>, style: Style = .square, showsLabel: Bool = true) {
        self.label = label; self._isChecked = isChecked; self.style = style; self.showsLabel = showsLabel
    }

    private var box: CGFloat { style == .square ? 18 : EqualTokens.Size.iconMedium } // DS: no token (Equal AI box 18)
    private var checkSize: CGFloat { style == .square ? box * 0.55 : EqualTokens.Size.iconSmall } // DS: no token (0.55 ratio)

    public var body: some View {
        Button { isChecked.toggle() } label: {
            HStack(spacing: EqualTokens.Spacing.scaleCompact) {
                ZStack {
                    RoundedRectangle(cornerRadius: EqualTokens.Radius.scaleXs, style: .continuous)
                        .fill(isChecked ? (style == .square ? EqualTokens.Color.buttonPrimary : EqualTokens.Color.bgInverse)
                                        : .clear)
                    if !isChecked {
                        RoundedRectangle(cornerRadius: EqualTokens.Radius.scaleXs, style: .continuous)
                            .strokeBorder(EqualTokens.Color.componentSelectionEdge,
                                          lineWidth: style == .square ? EqualTokens.Stroke.thick : EqualTokens.Stroke.medium)
                    }
                    if isChecked {
                        Image(dsIcon: .checkmark)
                            .font(.system(size: checkSize, weight: .bold))
                            .foregroundStyle(style == .square ? EqualTokens.Color.textOnAction : EqualTokens.Color.textOnInverse)
                    }
                }
                .frame(width: box, height: box)
                if showsLabel {
                    Text(label).equalTextStyle(EqualTokens.Text.roleRowBody).foregroundStyle(EqualTokens.Color.textPrimary)
                }
            }
            .frame(minWidth: EqualTokens.Size.controlMinTapTarget, minHeight: EqualTokens.Size.controlMinTapTarget,
                   alignment: .leading)
            .contentShape(Rectangle())
        }
        .buttonStyle(.plain)
        .accessibilityElement(children: .ignore)
        .accessibilityLabel(label)
        .accessibilityAddTraits(isChecked ? [.isButton, .isSelected] : .isButton)
        .accessibilityValue(isChecked ? Text(EqualKitStrings.checked) : Text(EqualKitStrings.notChecked))
    }
}

// MARK: - Radio

// DS component: Radio
/// Radio · Messages EqualRadio: 20, ring 2 (selection.edge off, bg.inverse on), dot 10 bg.inverse (the ink, D21).
/// Equal AI adopts it tinted button.primary (`tint: .brand`).
public struct EqualRadio: View {
    public enum Tint: Sendable { case ink, brand }

    let label: String
    var isSelected: Bool
    var tint: Tint
    var showsLabel: Bool
    let action: () -> Void

    public init(_ label: String, isSelected: Bool, tint: Tint = .ink, showsLabel: Bool = true, action: @escaping () -> Void) {
        self.label = label; self.isSelected = isSelected; self.tint = tint; self.showsLabel = showsLabel; self.action = action
    }

    private var on: Color { tint == .ink ? EqualTokens.Color.bgInverse : EqualTokens.Color.buttonPrimary }

    public var body: some View {
        Button(action: action) {
            HStack(spacing: EqualTokens.Spacing.scaleCompact) {
                ZStack {
                    Circle().strokeBorder(isSelected ? on : EqualTokens.Color.componentSelectionEdge, lineWidth: EqualTokens.Stroke.thick)
                    if isSelected {
                        Circle().fill(on).frame(width: 10, height: 10) // DS: no token (dot 10)
                    }
                }
                .frame(width: EqualTokens.Size.iconMedium, height: EqualTokens.Size.iconMedium)
                if showsLabel {
                    Text(label).equalTextStyle(EqualTokens.Text.roleRowTitle).foregroundStyle(EqualTokens.Color.textPrimary)
                }
            }
            .frame(minWidth: EqualTokens.Size.controlMinTapTarget, minHeight: EqualTokens.Size.controlMinTapTarget,
                   alignment: .leading)
            .contentShape(Rectangle())
        }
        .buttonStyle(.plain)
        .accessibilityElement(children: .ignore)
        .accessibilityLabel(label)
        .accessibilityAddTraits(isSelected ? [.isButton, .isSelected] : .isButton)
    }
}

// MARK: - Text field

/// Text field spec "Type" axis.
public enum EqualTextFieldType: String, CaseIterable, Sendable {
    /// Equal AI PillField (phone, name): 20 at the sides, helper centred; focus text.action 1.5; error feedback.error 1.5.
    case pill
    /// Messages Field: focus text.primary.
    case field
    /// Messages Search: focus text.primary, with a 20 magnifier.
    case search
    /// Equal AI AddressFormField: focus text.action 1.5.
    case address
}

// DS component: Text field
/// Every type is the field contract (D23): a capsule 48 high (size.layout.field-height) with a stroke.medium edge, input
/// in roleInput, helper and error in roleHelper, 8 below. Field, search and address sit on bg.raised; the pill type
/// (Old UI PillField) has no fill. It grows with larger text, never shrinks.
public struct EqualTextField: View {
    let placeholder: String
    @Binding var text: String
    var type: EqualTextFieldType
    var helper: String?
    var error: String?
    var leadingIcon: DSIcon?
    /// Draws the Focused variant without a keyboard (previews, docs).
    var forceFocused: Bool

    @FocusState private var focused: Bool
    @ScaledMetric(relativeTo: .body) private var iconSize = EqualTokens.Size.iconMedium

    public init(_ placeholder: String, text: Binding<String>, type: EqualTextFieldType = .pill, helper: String? = nil,
                error: String? = nil, leadingIcon: DSIcon? = nil, forceFocused: Bool = false) {
        self.placeholder = placeholder; self._text = text; self.type = type; self.helper = helper; self.error = error
        self.leadingIcon = leadingIcon; self.forceFocused = forceFocused
    }

    private var isFocused: Bool { focused || forceFocused }
    private var hasError: Bool { error != nil }

    private var edgeColor: Color {
        if hasError { return EqualTokens.Color.feedbackError }
        switch type {
        case .pill, .address:
            return isFocused ? EqualTokens.Color.textAction : EqualTokens.Color.strokeMedium
        case .field, .search:
            return isFocused ? EqualTokens.Color.textPrimary : EqualTokens.Color.strokeMedium
        }
    }

    private var edgeWidth: CGFloat {
        (isFocused || hasError) && (type == .pill || type == .address || hasError)
            ? EqualTokens.Stroke.selection : EqualTokens.Stroke.border
    }

    private var fill: Color {
        // Field, search and address: bg.raised on a page, card or sheet (D21). The pill type has no fill.
        type == .pill ? .clear : EqualTokens.Color.bgRaised
    }

    private let shape = Capsule(style: .continuous)

    public var body: some View {
        VStack(spacing: EqualTokens.Spacing.layoutTitleGap) {
            HStack(spacing: EqualTokens.Spacing.scaleSmall) {
                if let icon = type == .search ? DSIcon.search : leadingIcon {
                    Image(dsIcon: icon)
                        .resizable().scaledToFit().frame(width: iconSize, height: iconSize)
                        .foregroundStyle(EqualTokens.Color.textSecondary)
                        .accessibilityHidden(true)
                }
                TextField("", text: $text, prompt: Text(placeholder).foregroundStyle(EqualTokens.Color.textPlaceholder))
                    .focused($focused)
                    .equalTextStyle(EqualTokens.Text.roleInput)
                    .foregroundStyle(EqualTokens.Color.textPrimary)
                    .tint(type == .pill || type == .address ? EqualTokens.Color.textAction : EqualTokens.Color.textPrimary)
                    .accessibilityLabel(placeholder)
                    .accessibilityValue(text)
                    .accessibilityHint(error ?? helper ?? "")
            }
            .padding(.horizontal, type == .pill ? EqualTokens.Spacing.scaleComfortable : EqualTokens.Spacing.scaleMedium)
            .padding(.vertical, EqualTokens.Spacing.scaleCompact) // only bites when larger text needs the room
            .frame(minHeight: EqualTokens.Size.layoutFieldHeight)
            .background(fill, in: shape)
            .overlay(shape.stroke(edgeColor, lineWidth: edgeWidth))
            .contentShape(shape)
            .onTapGesture { focused = true }
            .animation(.easeInOut(duration: EqualTokens.Motion.durationFast), value: isFocused)

            if let message = error ?? helper {
                Text(message)
                    .equalTextStyle(EqualTokens.Text.roleHelper)
                    .foregroundStyle(hasError ? EqualTokens.Color.feedbackError : EqualTokens.Color.textSecondary)
                    .multilineTextAlignment(.center)
                    .frame(maxWidth: .infinity, alignment: type == .pill ? .center : .leading)
                    .accessibilityHidden(true)
            }
        }
    }
}

// MARK: - Filter chip

// DS component: Filter chip
/// Filter chip (Messages · NEW): 36 high (size.layout.pill-height), 16 side padding, capsule, icon 20 with a 6 gap
/// (D23; Messages ships 32 and 12). Unselected: clear (no fill) with a stroke.medium edge. Selected: bg.fill, no edge. The
/// label is roleChip in both, so selecting never changes the width. Rows sit 8 apart, 16 from the edge.
public struct FilterChip: View {
    let label: String
    var isSelected: Bool
    var icon: DSIcon?
    var forcePressed: Bool
    let action: () -> Void

    public init(_ label: String, isSelected: Bool, icon: DSIcon? = nil, forcePressed: Bool = false, action: @escaping () -> Void) {
        self.label = label; self.isSelected = isSelected; self.icon = icon; self.forcePressed = forcePressed; self.action = action
    }

    public var body: some View {
        Button(action: action) {
            HStack(spacing: EqualTokens.Spacing.optical6) {
                if let icon {
                    Image(dsIcon: icon).resizable().scaledToFit()
                        .frame(width: EqualTokens.Size.iconMedium, height: EqualTokens.Size.iconMedium)
                        .accessibilityHidden(true)
                }
                Text(label)
            }
        }
        .buttonStyle(ChipStyle(isSelected: isSelected, forcePressed: forcePressed))
        .accessibilityLabel(label)
        .accessibilityAddTraits(isSelected ? .isSelected : [])
    }

    private struct ChipStyle: ButtonStyle {
        let isSelected: Bool
        let forcePressed: Bool
        func makeBody(configuration: Configuration) -> some View {
            let down = configuration.isPressed || forcePressed
            configuration.label
                .equalTextStyle(EqualTokens.Text.roleChip)
                .foregroundStyle(EqualTokens.Color.textPrimary)
                .padding(.horizontal, EqualTokens.Spacing.layoutPillPadding)
                .frame(minHeight: EqualTokens.Size.layoutPillHeight) // the chip contract (D23): 36 high, 16 sides
                .background(Capsule().fill(isSelected ? EqualTokens.Color.bgFill : .clear)) // unselected is clear, edge only
                .overlay {
                    if !isSelected { Capsule().strokeBorder(EqualTokens.Color.strokeMedium, lineWidth: EqualTokens.Stroke.border) }
                }
                .overlay { if down { Capsule().fill(EqualTokens.Color.fillSubtle) } }
                .frame(minHeight: EqualTokens.Size.controlMinTapTarget)
                .contentShape(Rectangle())
        }
    }
}

// MARK: - Action chip

// DS component: Action chip; Suggestion chip
/// Action chip (D25): the next step Equal offers, one tap. One component, two app styles, picked from the brand. Both:
/// 44 high, capsule, 8 to the label, roleChip, one line. An AI action, so it leads with an emoji, not an icon (D17):
/// untinted, the same on Android, hidden from VoiceOver.
/// Equal AI: raised (stroke 1.5, elevation.level1), 20 at the sides, text.primary labels. Neutral for read, Suggested for
/// unread. It has no Highlight or Commit: both draw as Suggested.
/// Messages: flat (stroke 1), 16 at the sides. Neutral, Suggested, Highlight, Commit (action green; one per row).
public struct ActionChip: View {
    public enum Style: String, CaseIterable, Sendable { case neutral, suggested, highlight, commit }

    let label: String
    var style: Style
    var emoji: String?
    let action: () -> Void

    public init(_ label: String, style: Style = .neutral, emoji: String? = nil, action: @escaping () -> Void) {
        self.label = label; self.style = style; self.emoji = emoji; self.action = action
    }

    private var isRaised: Bool { EqualKitBrand.current == .equalAI }

    private var look: Style { isRaised && style != .neutral ? .suggested : style }

    private var fill: Color {
        switch look {
        case .neutral, .highlight: return EqualTokens.Color.bgRaised
        case .suggested: return EqualTokens.Color.fillBrandTint
        case .commit: return EqualTokens.Color.buttonPrimary
        }
    }

    private var ink: Color {
        if isRaised { return EqualTokens.Color.textPrimary }
        switch look {
        case .neutral: return EqualTokens.Color.textPrimary
        case .suggested, .highlight: return EqualTokens.Color.textAction
        case .commit: return EqualTokens.Color.textOnAction
        }
    }

    private var edge: Color? {
        if isRaised { return EqualTokens.Color.strokeMedium }
        switch look {
        case .neutral: return EqualTokens.Color.strokeMedium
        case .suggested: return EqualTokens.Color.actionStrokeUnread
        case .highlight: return EqualTokens.Color.textAction // an action-coloured edge (D21)
        case .commit: return nil
        }
    }

    public var body: some View {
        Button(action: action) {
            HStack(spacing: EqualTokens.Spacing.scaleSmall) {
                if let emoji {
                    let slot: CGFloat = isRaised ? 18 : EqualTokens.Size.iconSmall // DS: no token (18 slot on Equal AI)
                    Text(emoji).font(.system(size: isRaised ? 14 : 13)) // DS: no token (emoji 14 in 18, 13 in 16)
                        .frame(width: slot, height: slot)
                        .accessibilityHidden(true)
                }
                Text(label).equalTextStyle(EqualTokens.Text.roleChip).lineLimit(1)
            }
            .foregroundStyle(ink)
            .padding(.horizontal, isRaised ? EqualTokens.Spacing.scaleComfortable : EqualTokens.Spacing.scaleMedium)
            .frame(minHeight: EqualTokens.Size.controlHeightMedium)
            .background { ground }
            .overlay {
                if let edge { Capsule().strokeBorder(edge, lineWidth: isRaised ? EqualTokens.Stroke.medium : EqualTokens.Stroke.border) }
            }
            .contentShape(Capsule())
        }
        .buttonStyle(PressFade())
        .accessibilityLabel(label)
    }

    @ViewBuilder private var ground: some View {
        if isRaised { Capsule().fill(fill).equalShadow(EqualTokens.Elevation.level1) } else { Capsule().fill(fill) }
    }
}

// DS component: Suggestion chip
/// Retired by D25: the same chip under its old Messages name.
@available(*, deprecated, renamed: "ActionChip")
public typealias SuggestionChip = ActionChip

// DS helper: press feedback for chips and cards
/// Plain press feedback for chips and cards: opacity.pressed, no scale.
struct PressFade: ButtonStyle {
    func makeBody(configuration: Configuration) -> some View {
        configuration.label.opacity(configuration.isPressed ? EqualTokens.Opacity.pressed : EqualTokens.Opacity.full)
    }
}

// MARK: - Badge

// DS component: Badge
/// Badge (Messages extension · NEW). Count/Action: micro tabular SemiBold, min 20, 6 padding, badge.action-fill with
/// badge.action-label. Count/Danger: button.danger + text.on-danger. Dot/Action: 12. Label: the tag shape (D23) with a
/// 0.5 hairline outline, micro in text.secondary.
public struct EqualBadge: View {
    public enum Kind: Sendable { case count(Int), dot, label(String) }
    public enum Tone: Sendable { case action, danger }

    var kind: Kind
    var tone: Tone

    public init(_ kind: Kind, tone: Tone = .action) { self.kind = kind; self.tone = tone }

    public var body: some View {
        switch kind {
        case .count(let n):
            Text(n > 99 ? "99+" : "\(n)") // DS: no token (cap at 99+ is a kit choice)
                .equalTextStyle(EqualTokens.Text.roleMicro.with(weight: .semibold))
                .monospacedDigit()
                .foregroundStyle(tone == .action ? EqualTokens.Color.componentBadgeActionLabel : EqualTokens.Color.textOnDanger)
                .padding(.horizontal, EqualTokens.Spacing.optical6)
                .frame(minWidth: EqualTokens.Size.iconMedium, minHeight: EqualTokens.Size.iconMedium)
                .background(Capsule().fill(tone == .action ? EqualTokens.Color.componentBadgeActionFill : EqualTokens.Color.buttonDanger))
                .accessibilityLabel(tone == .action ? EqualKitStrings.unreadCount(n) : EqualKitStrings.notSentCount(n))
        case .dot:
            Circle()
                .fill(tone == .action ? EqualTokens.Color.buttonPrimary : EqualTokens.Color.buttonDanger)
                .frame(width: EqualTokens.Size.iconXs, height: EqualTokens.Size.iconXs)
                .accessibilityLabel(EqualKitStrings.unread)
        case .label(let text):
            Text(text)
                .equalTextStyle(EqualTokens.Text.roleMicro)
                .foregroundStyle(EqualTokens.Color.textSecondary)
                .modifier(TagBox())
                .overlay(TagBox.shape.strokeBorder(EqualTokens.Color.strokeMedium, lineWidth: EqualTokens.Stroke.hairline))
        }
    }
}

// MARK: - Tag

/// The one tag shape (D23), shared by Tag and Badge · Label: 20 high, 6 at the sides, radius 8.
private struct TagBox: ViewModifier {
    static let shape = RoundedRectangle(cornerRadius: EqualTokens.Radius.layoutTag, style: .continuous)
    func body(content: Content) -> some View {
        content
            .padding(.horizontal, EqualTokens.Spacing.optical6)
            .frame(minHeight: EqualTokens.Size.layoutTagHeight)
    }
}

// DS component: Tag
/// Tag (Equal AI core). One shape, micro label; only the colour differs. Outline (DSOutlineTag): text.secondary with a
/// stroke.strong 1 edge. New: text.on-action on the gradient #29C75C → #008D38, left to right (raw feature art).
public struct EqualTag: View {
    public enum Kind: String, CaseIterable, Sendable { case outline, new }

    let label: String
    var kind: Kind

    public init(_ label: String, kind: Kind = .outline) { self.label = label; self.kind = kind }

    public var body: some View {
        switch kind {
        case .outline:
            Text(label)
                .equalTextStyle(EqualTokens.Text.roleMicro)
                .foregroundStyle(EqualTokens.Color.textSecondary)
                .modifier(TagBox())
                .overlay(TagBox.shape.strokeBorder(EqualTokens.Color.strokeStrong, lineWidth: EqualTokens.Stroke.border))
        case .new:
            Text(label)
                .equalTextStyle(EqualTokens.Text.roleMicro)
                .foregroundStyle(EqualTokens.Color.textOnAction) // a label on the green gradient
                .modifier(TagBox())
                .background(
                    LinearGradient(colors: [Color(composerHex: 0x29C75C), Color(composerHex: 0x008D38)], // DS: no token (Tag · New, feature art)
                                   startPoint: .leading, endPoint: .trailing),
                    in: TagBox.shape)
        }
    }
}

// MARK: - Avatar

// DS helper: the Equal six-dot mark as a shape
/// The Equal six-dot mark (assets/brand/equal-glyph-brand.svg, 20.71 × 18.15): two rows of three lobes.
public struct EqualGlyph: Shape {
    public init() {}
    public func path(in rect: CGRect) -> Path {
        // Geometry of the brand SVG, normalised to its 20.71 × 18.15 box.
        let w: CGFloat = 20.71, h: CGFloat = 18.1504 // DS: no token (brand glyph geometry)
        let rx: CGFloat = 3.4864, ry: CGFloat = 3.6265 // DS: no token
        let xs: [CGFloat] = [3.4864, 10.355, 17.2236], ys: [CGFloat] = [3.6265, 14.5239] // DS: no token
        let sx = rect.width / w, sy = rect.height / h
        var p = Path()
        for y in ys { for x in xs {
            p.addEllipse(in: CGRect(x: rect.minX + (x - rx) * sx, y: rect.minY + (y - ry) * sy, width: 2 * rx * sx, height: 2 * ry * sy))
        } }
        return p
    }
}

// DS component: Avatar
/// Avatar (Messages · NEW; Equal AI uses Contact avatar). Circle. Initials: tone ground + tone ink, Bold at .36 of
/// the size. Photo: an image fill. Equal mark: the action green with the Equal glyph at .42. Tone comes from the name
/// hash, never by hand (cycle: green, blue, purple, orange, teal, pink). With no initials to show (no name, a phone
/// number) it is the neutral placeholder: a bg.fill ground with the person glyph in text.secondary, never a tone.
/// `inContacts`: a saved contact wears a contact icon, never a tick (D19). People only, at 40 and up.
public struct EqualAvatar: View {
    public enum Kind: Sendable { case initials(String), photo(Image), equalMark }
    public enum Size: CaseIterable, Sendable {
        case s20, s24, s32, s40, s50, s52, s60, s96
        var points: CGFloat {
            switch self {
            case .s20: return EqualTokens.Size.avatarXxs
            case .s24: return EqualTokens.Size.avatarXs
            case .s32: return EqualTokens.Size.avatarSmall
            case .s40: return EqualTokens.Size.avatarMedium
            case .s50: return EqualTokens.Size.avatarChatListCompact
            case .s52: return EqualTokens.Size.avatarList
            case .s60: return EqualTokens.Size.avatarChatList
            case .s96: return EqualTokens.Size.avatarXl
            }
        }
    }
    public enum Tone: CaseIterable, Sendable {
        case green, blue, purple, orange, teal, pink
        var ground: Color {
            switch self {
            case .green: return EqualTokens.Color.componentAvatarToneGreenGround
            case .blue: return EqualTokens.Color.componentAvatarToneBlueGround
            case .purple: return EqualTokens.Color.componentAvatarTonePurpleGround
            case .orange: return EqualTokens.Color.componentAvatarToneOrangeGround
            case .teal: return EqualTokens.Color.componentAvatarToneTealGround
            case .pink: return EqualTokens.Color.componentAvatarTonePinkGround
            }
        }
        var ink: Color {
            switch self {
            case .green: return EqualTokens.Color.componentAvatarToneGreenInk
            case .blue: return EqualTokens.Color.componentAvatarToneBlueInk
            case .purple: return EqualTokens.Color.componentAvatarTonePurpleInk
            case .orange: return EqualTokens.Color.componentAvatarToneOrangeInk
            case .teal: return EqualTokens.Color.componentAvatarToneTealInk
            case .pink: return EqualTokens.Color.componentAvatarTonePinkInk
            }
        }
        /// A stable hash (String.hashValue changes per launch).
        static func forName(_ name: String) -> Tone {
            let sum = name.unicodeScalars.reduce(0) { $0 &+ Int($1.value) }
            return allCases[sum % allCases.count]
        }
    }

    var kind: Kind
    var size: Size
    var accessibilityName: String?
    var inContacts: Bool

    public init(_ kind: Kind, size: Size = .s40, accessibilityName: String? = nil, inContacts: Bool = false) {
        self.kind = kind; self.size = size; self.accessibilityName = accessibilityName; self.inContacts = inContacts
    }

    /// The badge shows on people only (never the Equal mark, D18) and only where it can be read (40 and up).
    private var showsContact: Bool {
        if case .equalMark = kind { return false }
        return inContacts && size.points >= EqualTokens.Size.avatarMedium
    }
    private func label(_ name: String) -> String { showsContact ? EqualKitStrings.savedContact(name) : name }

    static func initials(of name: String) -> String {
        // Letters only: a phone number or emoji gets no initials (the avatar falls back to the person glyph).
        let parts = name.split(whereSeparator: \.isWhitespace).filter { $0.first?.isLetter == true }.prefix(2)
        return parts.compactMap { $0.first.map(String.init) }.joined().uppercased()
    }

    public var body: some View {
        let d = size.points
        Group {
            switch kind {
            case .initials(let name):
                let letters = Self.initials(of: name)
                if letters.isEmpty {
                    // No letters to show (no name, a phone number): the neutral person placeholder, never a tone.
                    Circle().fill(EqualTokens.Color.bgFill).overlay {
                        Image(dsIcon: .person)
                            .font(.system(size: d * 0.5)) // DS: no token (glyph at .5 of size)
                            .foregroundStyle(EqualTokens.Color.textSecondary)
                    }
                    .accessibilityLabel(label(accessibilityName ?? (name.isEmpty ? EqualKitStrings.avatarDefault : name)))
                } else {
                    let tone = Tone.forName(name)
                    Circle().fill(tone.ground).overlay {
                        Text(letters)
                            .font(.custom(EqualTokens.Typography.familyBase, fixedSize: d * 0.36).weight(.bold)) // DS: no token (.36 of size)
                            .foregroundStyle(tone.ink)
                    }
                    .accessibilityLabel(label(accessibilityName ?? name))
                }
            case .photo(let image):
                image.resizable().scaledToFill().frame(width: d, height: d).clipShape(Circle())
                    .background(Circle().fill(EqualTokens.Color.bgFill)) // the neutral disc behind a missing photo
                    .accessibilityLabel(label(accessibilityName ?? EqualKitStrings.photo))
            case .equalMark:
                Circle().fill(EqualTokens.Color.buttonPrimary).overlay {
                    EqualGlyph().foregroundStyle(EqualTokens.Color.textOnAction) // a glyph takes a text token
                        .frame(width: d * 0.42, height: d * 0.42 * 18.1504 / 20.71) // DS: no token (.42 of size; glyph aspect)
                }
                .accessibilityLabel(accessibilityName ?? EqualKitStrings.equalName)
            }
        }
        .frame(width: d, height: d)
        .overlay(alignment: .topLeading) {
            if showsContact {
                let b = min(24, d * 0.36) // DS: no token (the badge is .36 of the size, 24 at most)
                let at = d / 2 + (d / 2 - b / 4) / 2.0.squareRoot() - b / 2 // DS: no token (on the edge, at 45 degrees)
                Image(dsIcon: .accountCircleFill).resizable().scaledToFit()
                    .foregroundStyle(EqualTokens.Color.textAction)
                    .frame(width: b * 0.8, height: b * 0.8) // DS: no token (a ring of .1 of the badge)
                    .frame(width: b, height: b)
                    .background(Circle().fill(EqualTokens.Color.bgSurface))
                    .offset(x: at, y: at)
                    .accessibilityHidden(true) // the label says "saved contact"
            }
        }
        .accessibilityAddTraits(.isImage)
    }
}

// MARK: - Previews

#Preview("Toggle · DS / Settings / Native × on/off/disabled") {
    struct Demo: View {
        @State var a = true
        @State var b = false
        var body: some View {
            VStack(alignment: .leading, spacing: EqualTokens.Spacing.scaleMedium) {
                HStack { EqualToggle("Mute", isOn: $a, type: .ds, glyphs: (.notification, .notificationsOff)); EqualToggle("Mute", isOn: $b, type: .ds) }
                HStack { EqualToggle("AI data sharing", isOn: $a, type: .settings); EqualToggle("Snooze", isOn: $b, type: .settings)
                    EqualToggle("Off", isOn: .constant(true), type: .settings).disabled(true) }
                HStack { EqualToggle("Read receipts", isOn: $a, type: .native); EqualToggle("Typing", isOn: $b, type: .native)
                    EqualToggle("Off", isOn: .constant(false), type: .native).disabled(true) }
            }
            .padding(EqualTokens.Spacing.layoutScreenMargin)
            .background(EqualTokens.Color.bgPrimary)
        }
    }
    return Demo()
}

#Preview("Toggle · dark") {
    HStack { EqualToggle("On", isOn: .constant(true)); EqualToggle("Off", isOn: .constant(false)) }
        .padding().background(EqualTokens.Color.bgPrimary).preferredColorScheme(.dark)
}

#Preview("Checkbox & Radio") {
    VStack(alignment: .leading, spacing: EqualTokens.Spacing.scaleSmall) {
        EqualCheckbox("Forward calls", isChecked: .constant(false))
        EqualCheckbox("Forward calls", isChecked: .constant(true))
        EqualCheckbox("Select", isChecked: .constant(false), style: .squareInk)
        EqualCheckbox("Select", isChecked: .constant(true), style: .squareInk)
        EqualRadio("8 hours", isSelected: false) {}
        EqualRadio("1 week", isSelected: true) {}
        EqualRadio("Always", isSelected: true, tint: .brand) {}
    }
    .padding(EqualTokens.Spacing.layoutScreenMargin)
    .background(EqualTokens.Color.bgPrimary)
}

#Preview("Text field · types × states") {
    VStack(spacing: EqualTokens.Spacing.scaleMedium) {
        EqualTextField("Enter your name", text: .constant(""))
        EqualTextField("Enter your name", text: .constant("Asha Rao"))
        EqualTextField("Enter your name", text: .constant("Asha"), helper: "We'll show this to your contacts", forceFocused: true)
        EqualTextField("Phone number", text: .constant("98765"), error: "Enter a 10-digit number")
        EqualTextField("Message", text: .constant(""), type: .field)
        EqualTextField("Message", text: .constant("Hello"), type: .field, forceFocused: true)
        EqualTextField("Search", text: .constant(""), type: .search)
        EqualTextField("Flat, house no.", text: .constant(""), type: .address)
        EqualTextField("Flat, house no.", text: .constant("12B"), type: .address, forceFocused: true)
    }
    .padding(EqualTokens.Spacing.layoutScreenMargin)
    .background(EqualTokens.Color.bgPrimary)
}

#Preview("Text field · dark") {
    VStack { EqualTextField("Enter your name", text: .constant(""), forceFocused: true)
        EqualTextField("Search", text: .constant(""), type: .search) }
        .padding().background(EqualTokens.Color.bgPrimary).preferredColorScheme(.dark)
}

#Preview("Chips") {
    VStack(alignment: .leading, spacing: EqualTokens.Spacing.scaleMedium) {
        HStack(spacing: EqualTokens.Spacing.scaleSmall) {
            FilterChip("All", isSelected: true) {}
            FilterChip("Family", isSelected: false) {}
            FilterChip("Work", isSelected: false, forcePressed: true) {}
        }
        ForEach(ActionChip.Style.allCases, id: \.self) { style in
            ActionChip("Split ₹2,400", style: style, emoji: "💸") {}
        }
    }
    .padding(EqualTokens.Spacing.layoutScreenMargin)
    .background(EqualTokens.Color.bgPrimary)
}

#Preview("Badge & Tag") {
    HStack(spacing: EqualTokens.Spacing.scaleMedium) {
        EqualBadge(.count(2)); EqualBadge(.count(128)); EqualBadge(.count(3), tone: .danger)
        EqualBadge(.dot); EqualBadge(.label("Muted"))
        EqualTag("BETA"); EqualTag("NEW", kind: .new)
    }
    .padding(EqualTokens.Spacing.layoutScreenMargin)
    .background(EqualTokens.Color.bgPrimary)
}

#Preview("Badge & Tag · dark") {
    HStack { EqualBadge(.count(2)); EqualBadge(.dot); EqualTag("BETA"); EqualTag("NEW", kind: .new) }
        .padding().background(EqualTokens.Color.bgPrimary).preferredColorScheme(.dark)
}

#Preview("Avatar · kinds, tones, sizes") {
    VStack(spacing: EqualTokens.Spacing.scaleMedium) {
        HStack { ForEach(["Gita Sharma", "Ravi K", "Meena", "Arjun Das", "Lata", "Om Prakash"], id: \.self) {
            EqualAvatar(.initials($0), size: .s52) } }
        HStack {
            ForEach(EqualAvatar.Size.allCases, id: \.self) { EqualAvatar(.equalMark, size: $0) }
        }
        EqualAvatar(.photo(Image(dsIcon: .person)), size: .s96, accessibilityName: "Asha")
        HStack { ForEach([EqualAvatar.Size.s32, .s40, .s52, .s60, .s96], id: \.self) { EqualAvatar(.initials("Asha Rao"), size: $0, inContacts: true) } }
    }
    .padding(EqualTokens.Spacing.layoutScreenMargin)
    .background(EqualTokens.Color.bgPrimary)
}

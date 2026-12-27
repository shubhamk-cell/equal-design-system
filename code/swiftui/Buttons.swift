//  Equal design system · component code for SwiftUI. This file lives in the design system repository at
//  code/swiftui/Buttons.swift. Change it there: every other copy (the equal-ds plugin keeps one) is synced from it.
//  Starter code built on the generated tokens: every `EqualTokens.*` name is in dist/ios/<Style>/EqualTokens.swift.
//  code/README.md says what else it needs. A `// DS component:` line names the component a view is the code for;
//  scripts/code_index.py reads those lines into code/index.json.
//
//  Buttons.swift · equal-ds SwiftUI reference kit
//
//  Button, Icon button, Glass button (Figma page "Buttons"), plus the kit helpers every other file uses:
//  DSIcon (SF Symbols by DSIcon meaning, from assets/icons.json), EqualKitBrand, TextStyle helpers.
//
//  Every value is an `EqualTokens.*` token from the generated EqualTokens.swift (kits/generated). A number written
//  as a literal is a value the DS gives with no token; each one carries `// DS: no token`.
//  `.equalTextStyle(_:)` and `.equalShadow(_:)` come from the generated file.

import SwiftUI

// MARK: - Kit helpers

/// Icons by DSIcon meaning (assets/icons.json → core.<meaning>.ios.sfSymbol). iOS draws SF Symbols only.
/// Mirrors the app's `Image(dsIcon: .add)`.
public struct DSIcon: Hashable, Sendable {
    public let meaning: String
    public let sfSymbol: String

    public static let add = DSIcon(meaning: "add", sfSymbol: "plus")
    public static let accountCircleFill = DSIcon(meaning: "accountCircleFill", sfSymbol: "person.crop.circle.fill")
    public static let arrowUp = DSIcon(meaning: "arrowUp", sfSymbol: "arrow.up")
    public static let back = DSIcon(meaning: "back", sfSymbol: "chevron.backward")
    public static let bell = DSIcon(meaning: "bell", sfSymbol: "bell")
    public static let notification = DSIcon(meaning: "notification", sfSymbol: "bell.fill")
    public static let notificationsOff = DSIcon(meaning: "notificationsOff", sfSymbol: "bell.slash.fill")
    public static let call = DSIcon(meaning: "call", sfSymbol: "phone")
    public static let phoneEnabled = DSIcon(meaning: "phoneEnabled", sfSymbol: "phone.fill")
    public static let chat = DSIcon(meaning: "chat", sfSymbol: "message")
    public static let chatFill = DSIcon(meaning: "chatFill", sfSymbol: "message.fill")
    public static let checkmark = DSIcon(meaning: "checkmark", sfSymbol: "checkmark")
    public static let checkCircle = DSIcon(meaning: "checkCircle", sfSymbol: "checkmark.circle")
    public static let doneAll = DSIcon(meaning: "doneAll", sfSymbol: "checkmark.circle.fill")
    public static let chevronForward = DSIcon(meaning: "chevronForward", sfSymbol: "chevron.forward")
    public static let close = DSIcon(meaning: "close", sfSymbol: "xmark")
    public static let closeCircle = DSIcon(meaning: "closeCircle", sfSymbol: "xmark.circle.fill")
    public static let delete = DSIcon(meaning: "delete", sfSymbol: "trash")
    public static let edit = DSIcon(meaning: "edit", sfSymbol: "pencil")
    public static let errorCircle = DSIcon(meaning: "errorCircle", sfSymbol: "exclamationmark.circle.fill")
    public static let flame = DSIcon(meaning: "flame", sfSymbol: "flame.fill")
    public static let gear = DSIcon(meaning: "gear", sfSymbol: "gear")
    public static let globe = DSIcon(meaning: "globe", sfSymbol: "globe")
    public static let info = DSIcon(meaning: "info", sfSymbol: "info.circle")
    public static let keyboard = DSIcon(meaning: "keyboard", sfSymbol: "keyboard")
    public static let lock = DSIcon(meaning: "lock", sfSymbol: "lock.fill")
    public static let logout = DSIcon(meaning: "logout", sfSymbol: "rectangle.portrait.and.arrow.right")
    public static let mail = DSIcon(meaning: "mail", sfSymbol: "envelope")
    public static let messageCheck = DSIcon(meaning: "messageCheck", sfSymbol: "checkmark.message")
    public static let microphone = DSIcon(meaning: "microphone", sfSymbol: "mic.fill")
    public static let minus = DSIcon(meaning: "minus", sfSymbol: "minus")
    public static let moreVertical = DSIcon(meaning: "moreVertical", sfSymbol: "ellipsis")
    public static let mute = DSIcon(meaning: "mute", sfSymbol: "speaker.slash.fill")
    public static let offline = DSIcon(meaning: "offline", sfSymbol: "wifi.exclamationmark")
    public static let person = DSIcon(meaning: "person", sfSymbol: "person.fill")
    public static let refresh = DSIcon(meaning: "refresh", sfSymbol: "arrow.clockwise")
    public static let search = DSIcon(meaning: "search", sfSymbol: "magnifyingglass")
    public static let settings = DSIcon(meaning: "settings", sfSymbol: "gearshape")
    public static let share = DSIcon(meaning: "share", sfSymbol: "square.and.arrow.up")
    public static let shield = DSIcon(meaning: "shield", sfSymbol: "shield")
    public static let sparkles = DSIcon(meaning: "sparkles", sfSymbol: "sparkles")
    public static let stop = DSIcon(meaning: "stop", sfSymbol: "stop.fill")
    public static let warning = DSIcon(meaning: "warning", sfSymbol: "exclamationmark.triangle")
    public static let warningFill = DSIcon(meaning: "warningFill", sfSymbol: "exclamationmark.triangle.fill")
    public static let waveform = DSIcon(meaning: "waveform", sfSymbol: "waveform")
}

public extension Image {
    init(dsIcon: DSIcon) { self.init(systemName: dsIcon.sfSymbol) }
}

/// The generated EqualTokens.swift is per brand (dist/ios/EqualAI or Messages). The kit reads the brand from the
/// one brand flag the DS exposes, so the same source follows whichever file is in the target.
public enum EqualKitBrand: Sendable {
    case equalAI, messages

    public static var current: EqualKitBrand {
        // brand.component.button.loading-shows-label: true in Equal AI, false in Messages.
        EqualTokens.Brand.componentButtonLoadingShowsLabel ? .equalAI : .messages
    }

    /// Pressed scale: Equal AI .95, Messages .97 (Button spec).
    var pressedScale: CGFloat { self == .equalAI ? 0.95 : 0.97 } // DS: no token
}

public extension EqualTokens.TextStyle {
    /// A text style with one or more properties overridden by another token value.
    func with(weight: SwiftUI.Font.Weight? = nil, fontSize: CGFloat? = nil, lineHeight: CGFloat? = nil,
              italic: Bool? = nil, tracking: CGFloat? = nil) -> EqualTokens.TextStyle {
        EqualTokens.TextStyle(fontFamily: fontFamily, fontSize: fontSize ?? self.fontSize,
                              lineHeight: lineHeight ?? self.lineHeight, weight: weight ?? self.weight,
                              italic: italic ?? self.italic, tracking: tracking ?? self.tracking)
    }

    /// A Dynamic Type font for places that need a `Font` (Text concatenation). Views use `.equalTextStyle(_:)`.
    var kitFont: SwiftUI.Font {
        let anchor: SwiftUI.Font.TextStyle
        switch fontSize {
        case 30...: anchor = .largeTitle
        case 24..<30: anchor = .title
        case 21..<24: anchor = .title2
        case 19..<21: anchor = .title3
        case 17..<19: anchor = .body
        case 16..<17: anchor = .callout
        case 14..<16: anchor = .subheadline
        case 13..<14: anchor = .footnote
        case 12..<13: anchor = .caption
        default: anchor = .caption2
        }
        let font = SwiftUI.Font.custom(fontFamily, size: fontSize, relativeTo: anchor).weight(weight)
        return italic ? font.italic() : font
    }
}

// MARK: - Button

/// What a button is for: pick the kind by the action's job, never by the look (Button spec "Kind" axis, D22).
/// Two actions are always `.primary` + `.text`, never `.outline`. Never two filled buttons in one stack.
public enum EqualButtonVariant: String, CaseIterable, Sendable {
    /// The main action: one per screen, sheet, dialog or card that asks for an action (reversible ones too).
    case primary
    /// Only the middle action of three (Primary, Outline, Text): bg.raised with a stroke.medium edge.
    case outline
    /// An action on one row or card: component.button.tonal (Equal AI 8% action wash, Messages neutral fill).
    case tonal
    /// The way out (Not now, Cancel, Keep, Maybe later, help, links): no container.
    case text
    /// Only for what can't be undone (Delete, Remove for good), with a `.text` Cancel under it.
    case destructive
}

/// Button spec "Size" axis, picked by place (D22).
public enum EqualButtonSize: String, CaseIterable, Sendable {
    /// Small · 44, fit: rows, cards, banners.
    case small
    /// Regular · 48, fit and centred: empty and error states, in content, custom dialogs.
    case regular
    /// Large · 56, full width: the bottom of a screen and every stacked sheet action.
    case large

    var height: CGFloat {
        switch self {
        case .small: return EqualTokens.Size.controlHeightMedium
        case .regular: return EqualTokens.Size.controlHeightRegular
        case .large: return EqualTokens.Size.controlHeightLarge
        }
    }

    /// Fit-width side padding (Equal AI 20/24/28/32, Messages 16/20/24), bound to brand.component.button.padding-h-*.
    var horizontalPadding: CGFloat {
        switch self {
        case .small: return EqualTokens.Brand.componentButtonPaddingHSmall
        case .regular: return EqualTokens.Brand.componentButtonPaddingHRegular
        case .large: return EqualTokens.Brand.componentButtonPaddingHLarge
        }
    }

    /// Small: Subhead 15 SemiBold. Regular: Callout 16 Bold (Equal AI) / 15 SemiBold (Messages).
    /// Large: 17 Bold (Equal AI) / 17 SemiBold (Messages).
    var textStyle: EqualTokens.TextStyle {
        switch self {
        case .small:
            return EqualTokens.Text.scaleIosSubheadEmphasized
        case .regular:
            let size = EqualTokens.Brand.componentButtonLabelSizeRegular
            let lineHeight = size == EqualTokens.Typography.iosSizeSubhead
                ? EqualTokens.Typography.iosLineHeightSubhead : EqualTokens.Typography.iosLineHeightCallout
            return EqualTokens.Text.scaleIosCalloutEmphasized.with(
                weight: EqualTokens.Brand.componentButtonLabelStyleRegular, fontSize: size, lineHeight: lineHeight)
        case .large:
            return EqualTokens.Text.scaleIosBodyEmphasized.with(weight: EqualTokens.Brand.componentButtonLabelStyleLarge)
        }
    }
}

// DS helper: the drawn face of Button
/// The drawn button, shared by `EqualButtonStyle`, `PrimaryButtonStyle` and previews.
///
/// Pressed: Equal AI fades to brand.component.button.pressed-opacity (80%) and scales .95; Messages lays the pressed
/// overlay on top (brand.component.button.pressed-overlay = 1) and scales .97. Loading: Equal AI shows a system
/// ProgressView before the label (gap spacing.scale.small); Messages hides the label (keeping its width) behind the
/// arc spinner (brand.component.button.loading-shows-label). Disabled: button.disabled + text.on-action-disabled.
/// Outline is bg.raised with a stroke.medium edge (D21). Tonal is component.button.tonal with component.button.on-tonal (D22).
public struct EqualButtonFace<Label: View>: View {
    let label: Label
    var variant: EqualButtonVariant
    var size: EqualButtonSize
    var fullWidth: Bool
    var loading: Bool
    var pressed: Bool

    @Environment(\.isEnabled) private var isEnabled
    @Environment(\.accessibilityReduceMotion) private var reduceMotion

    private var brand: EqualKitBrand { .current }
    private var showsLabelWhileLoading: Bool { EqualTokens.Brand.componentButtonLoadingShowsLabel }

    private var container: Color {
        guard isEnabled else { return variant == .text ? .clear : EqualTokens.Color.buttonDisabled }
        switch variant {
        case .primary: return EqualTokens.Color.buttonPrimary
        case .tonal: return EqualTokens.Color.componentButtonTonal
        case .outline: return EqualTokens.Color.bgRaised // a control: bg.raised + stroke.medium edge (D21)
        case .text: return .clear
        case .destructive: return EqualTokens.Color.buttonDanger
        }
    }

    private var foreground: Color {
        guard isEnabled else {
            return variant == .text ? EqualTokens.Color.textActionDisabled : EqualTokens.Color.textOnActionDisabled
        }
        switch variant {
        case .primary: return EqualTokens.Color.textOnAction
        case .tonal: return EqualTokens.Color.componentButtonOnTonal
        case .outline, .text: return EqualTokens.Color.textPrimary
        case .destructive: return EqualTokens.Color.textOnDanger
        }
    }

    public var body: some View {
        let down = pressed && isEnabled && !loading
        let hideLabel = loading && !showsLabelWhileLoading
        HStack(spacing: EqualTokens.Spacing.scaleSmall) {
            if loading && showsLabelWhileLoading {
                ProgressView().progressViewStyle(.circular).tint(foreground)
            }
            label.opacity(hideLabel ? EqualTokens.Opacity.hidden : EqualTokens.Opacity.full)
        }
        .overlay { if hideLabel { EqualSpinner(color: foreground) } }
        .equalTextStyle(size.textStyle)
        .foregroundStyle(foreground)
        .multilineTextAlignment(.center)
        .lineLimit(brand == .equalAI ? 1 : 2) // DS: no token (Equal AI 1 line, Messages 2)
        .padding(.horizontal, size.horizontalPadding)
        .frame(maxWidth: fullWidth ? .infinity : nil)
        .frame(minHeight: size.height)
        .background(Capsule(style: .continuous).fill(container))
        .overlay {
            if variant == .outline && isEnabled {
                Capsule(style: .continuous).strokeBorder(EqualTokens.Color.strokeMedium, lineWidth: EqualTokens.Stroke.border)
            }
        }
        .overlay {
            if down && EqualTokens.Brand.componentButtonPressedOverlay > 0 {
                Capsule(style: .continuous).fill(EqualTokens.Color.fillSubtle)
            }
        }
        .opacity(down ? EqualTokens.Brand.componentButtonPressedOpacity : EqualTokens.Opacity.full)
        .scaleEffect(down && !reduceMotion ? brand.pressedScale : 1)
        // Every size keeps a 44 touch area (D4).
        .frame(minHeight: EqualTokens.Size.controlMinTapTarget)
        .contentShape(Rectangle())
        .animation(reduceMotion ? nil : .easeOut(duration: EqualTokens.Motion.durationQuick), value: down)
        .animation(.easeInOut(duration: EqualTokens.Motion.durationStandard), value: loading)
        .allowsHitTesting(!loading)
        .accessibilityValue(loading ? Text(EqualKitStrings.loading) : Text(verbatim: ""))
    }
}

// DS component: Button
/// The Equal button style: one look for every variant, size and state. `forcePressed` draws the Pressed variant
/// (previews, docs); real presses come from the configuration.
public struct EqualButtonStyle: ButtonStyle {
    public var variant: EqualButtonVariant = .primary
    public var size: EqualButtonSize = .regular
    public var fullWidth = false
    public var loading = false
    public var forcePressed = false

    public init(variant: EqualButtonVariant = .primary, size: EqualButtonSize = .regular, fullWidth: Bool = false,
                loading: Bool = false, forcePressed: Bool = false) {
        self.variant = variant; self.size = size; self.fullWidth = fullWidth
        self.loading = loading; self.forcePressed = forcePressed
    }

    public func makeBody(configuration: Configuration) -> some View {
        EqualButtonFace(label: configuration.label, variant: variant, size: size, fullWidth: fullWidth,
                        loading: loading, pressed: configuration.isPressed || forcePressed)
    }
}

// DS helper: label and icons of Button
/// Text with optional 20 pt icons either side, 8 apart (Button spec "Icons and width").
public struct EqualButtonLabel: View {
    let text: String
    var leadingIcon: DSIcon?
    var trailingIcon: DSIcon?
    @ScaledMetric(relativeTo: .body) private var iconSize = EqualTokens.Size.iconMedium

    public var body: some View {
        HStack(spacing: EqualTokens.Spacing.scaleSmall) {
            if let leadingIcon {
                Image(dsIcon: leadingIcon).resizable().scaledToFit().frame(width: iconSize, height: iconSize)
                    .accessibilityHidden(true)
            }
            Text(text)
            if let trailingIcon {
                Image(dsIcon: trailingIcon).resizable().scaledToFit().frame(width: iconSize, height: iconSize)
                    .accessibilityHidden(true)
            }
        }
    }
}

// DS component: Button
/// One Equal button. Same API shape as Messages' `EqualButton(_:variant:size:fullWidth:loading:leadingIcon:trailingIcon:action:)`
/// (`EqualButton(variant:size:)` in the DS code field); icons are DSIcon meanings instead of asset names.
///
///     EqualButton("Continue", variant: .primary, fullWidth: true) { … }
public struct EqualButton: View {
    let text: String
    var variant: EqualButtonVariant
    var size: EqualButtonSize
    var fullWidth: Bool
    var loading: Bool
    var leadingIcon: DSIcon?
    var trailingIcon: DSIcon?
    var forcePressed: Bool
    let action: () -> Void

    public init(_ text: String, variant: EqualButtonVariant = .primary, size: EqualButtonSize = .regular,
                fullWidth: Bool = false, loading: Bool = false, leadingIcon: DSIcon? = nil, trailingIcon: DSIcon? = nil,
                forcePressed: Bool = false, action: @escaping () -> Void) {
        self.text = text; self.variant = variant; self.size = size; self.fullWidth = fullWidth; self.loading = loading
        self.leadingIcon = leadingIcon; self.trailingIcon = trailingIcon; self.forcePressed = forcePressed
        self.action = action
    }

    public var body: some View {
        Button(action: action) {
            EqualButtonLabel(text: text, leadingIcon: leadingIcon, trailingIcon: trailingIcon)
        }
        .buttonStyle(EqualButtonStyle(variant: variant, size: size, fullWidth: fullWidth, loading: loading,
                                      forcePressed: forcePressed))
        .accessibilityLabel(text)
    }
}

// DS component: Button
/// Equal AI's primary button style. The DS code field names it `PrimaryButtonStyle(size:)`; this kit adds `kind`
/// and `fullWidth` so one style covers every Equal AI kind.
///
/// API note: the Equal AI app today ships `PrimaryButtonStyle(fullWidth:density:kind:)` and reads the size from
/// `.controlSize` (small/regular/large; mini is gone in D22, use small) and loading from the `\.isLoading` environment value. This reference
/// takes size and loading as arguments instead; map `.controlSize(.small)` → `size: .small`, and so on.
public struct PrimaryButtonStyle: ButtonStyle {
    public enum Kind: Sendable { case primary, outline, tonal, text, destructive }

    public var size: EqualButtonSize
    public var kind: Kind
    public var fullWidth: Bool
    public var loading: Bool

    public init(size: EqualButtonSize = .regular, kind: Kind = .primary, fullWidth: Bool = true, loading: Bool = false) {
        self.size = size; self.kind = kind; self.fullWidth = fullWidth; self.loading = loading
    }

    public func makeBody(configuration: Configuration) -> some View {
        let variant: EqualButtonVariant
        switch kind {
        case .primary: variant = .primary
        case .outline: variant = .outline
        case .tonal: variant = .tonal
        case .text: variant = .text
        case .destructive: variant = .destructive
        }
        return EqualButtonFace(label: configuration.label, variant: variant, size: size, fullWidth: fullWidth,
                               loading: loading, pressed: configuration.isPressed)
    }
}

// MARK: - Icon button

// DS component: Icon button
/// Icon button, circular. Control (Equal AI DSCircularIconButton: fill.control + a text.action glyph), Tonal (bg.fill),
/// Secondary (bg.raised + stroke.medium edge) and Text (Messages EqualIconButton). Selected puts bg.fill behind
/// Secondary and Text.
public struct EqualIconButton: View {
    public enum Kind: String, CaseIterable, Sendable { case control, tonal, secondary, text }
    public enum Size: CaseIterable, Sendable {
        case s28, s32, s44, s48
        var diameter: CGFloat {
            switch self {
            case .s28: return 28 // DS: no token (Equal AI control at 28)
            case .s32: return EqualTokens.Size.controlHeightSmall
            case .s44: return EqualTokens.Size.controlHeightMedium
            case .s48: return EqualTokens.Size.controlHeightRegular
            }
        }
        var glyph: CGFloat { self == .s28 ? EqualTokens.Size.iconSmall : EqualTokens.Size.iconMedium }
    }

    let icon: DSIcon
    let accessibilityLabel: String
    var kind: Kind
    var size: Size
    var isSelected: Bool
    var forcePressed: Bool
    let action: () -> Void

    public init(_ icon: DSIcon, accessibilityLabel: String, kind: Kind = .tonal, size: Size = .s44,
                isSelected: Bool = false, forcePressed: Bool = false, action: @escaping () -> Void) {
        self.icon = icon; self.accessibilityLabel = accessibilityLabel; self.kind = kind; self.size = size
        self.isSelected = isSelected; self.forcePressed = forcePressed; self.action = action
    }

    public var body: some View {
        Button(action: action) { Image(dsIcon: icon) }
            .buttonStyle(IconButtonStyle(kind: kind, size: size, isSelected: isSelected, forcePressed: forcePressed))
            .accessibilityLabel(accessibilityLabel)
            .accessibilityAddTraits(isSelected ? .isSelected : [])
    }

    struct IconButtonStyle: ButtonStyle {
        let kind: Kind
        let size: Size
        let isSelected: Bool
        let forcePressed: Bool
        @Environment(\.isEnabled) private var isEnabled
        @Environment(\.accessibilityReduceMotion) private var reduceMotion
        @ScaledMetric(relativeTo: .body) private var glyphScale: CGFloat = 1

        private var fill: Color {
            switch kind {
            case .control: return EqualTokens.Color.fillControl
            case .tonal: return EqualTokens.Color.bgFill
            case .secondary: return isSelected ? EqualTokens.Color.bgFill : EqualTokens.Color.bgRaised
            case .text: return isSelected ? EqualTokens.Color.bgFill : .clear
            }
        }

        private var glyphColor: Color {
            kind == .control ? EqualTokens.Color.textAction : EqualTokens.Color.textPrimary // an icon takes a text token (D21)
        }

        func makeBody(configuration: Configuration) -> some View {
            let down = (configuration.isPressed || forcePressed) && isEnabled
            configuration.label
                .font(.system(size: size.glyph * glyphScale, weight: .medium))
                .foregroundStyle(glyphColor)
                .frame(width: size.diameter, height: size.diameter)
                .background(Circle().fill(fill))
                .overlay {
                    if kind == .secondary && !isSelected {
                        Circle().strokeBorder(EqualTokens.Color.strokeMedium, lineWidth: EqualTokens.Stroke.border)
                    }
                }
                .overlay {
                    if down && EqualTokens.Brand.componentButtonPressedOverlay > 0 {
                        Circle().fill(EqualTokens.Color.fillSubtle)
                    }
                }
                .opacity(isEnabled ? (down ? EqualTokens.Brand.componentButtonPressedOpacity : EqualTokens.Opacity.full)
                                   : EqualTokens.Opacity.disabled)
                .scaleEffect(down && !reduceMotion ? EqualKitBrand.current.pressedScale : 1)
                .frame(minWidth: EqualTokens.Size.controlMinTapTarget, minHeight: EqualTokens.Size.controlMinTapTarget)
                .contentShape(Rectangle())
                .animation(reduceMotion ? nil : .easeOut(duration: EqualTokens.Motion.durationQuick), value: down)
        }
    }
}

// MARK: - Glass button

// DS component: Glass button
/// Equal AI's Liquid Glass circle. Same API shape as the app's `DSGlassButtonStyle(diameter:)`: with a diameter the
/// label is framed to it; without, padded by spacing.scale.medium. iOS 26 glass; before that ultraThinMaterial with a
/// 0.5 white-20% edge. Pressed: glass scales 1.1, material 0.95, opacity 0.7. The hit region grows to 44 (D4) without
/// changing the reported size.
public struct DSGlassButtonStyle: ButtonStyle {
    private let diameter: CGFloat?
    private let forcePressed: Bool

    public init(diameter: CGFloat? = nil, forcePressed: Bool = false) {
        self.diameter = diameter
        self.forcePressed = forcePressed
    }

    public func makeBody(configuration: Configuration) -> some View {
        GlassFace(label: configuration.label, diameter: diameter, pressed: configuration.isPressed || forcePressed)
    }

    private struct GlassFace<Label: View>: View {
        let label: Label
        let diameter: CGFloat?
        let pressed: Bool
        @Environment(\.accessibilityReduceMotion) private var reduceMotion

        private var glassSupported: Bool {
            if #available(iOS 26.0, *) { return true } else { return false }
        }

        var body: some View {
            let overhang = max(0, ((EqualTokens.Size.controlMinTapTarget - (diameter ?? EqualTokens.Size.controlMinTapTarget)) / 2).rounded(.up))
            let pressedScale: CGFloat = glassSupported ? 1.1 : 0.95 // DS: no token (glass 1.1 / material 0.95)
            surface
                .equalShadow(EqualTokens.Elevation.level1)
                .scaleEffect(pressed && !reduceMotion ? pressedScale : 1)
                .opacity(pressed ? 0.7 : EqualTokens.Opacity.full) // DS: no token (pressed opacity 0.7)
                .padding(overhang)
                .contentShape(Circle())
                .padding(-overhang)
                .animation(reduceMotion ? nil : .easeOut(duration: EqualTokens.Motion.durationQuick), value: pressed)
        }

        @ViewBuilder private var sized: some View {
            if let diameter {
                label.frame(width: diameter, height: diameter)
            } else {
                label.padding(EqualTokens.Spacing.scaleMedium)
            }
        }

        @ViewBuilder private var surface: some View {
            if #available(iOS 26.0, *) {
                sized.glassEffect(.regular, in: .circle)
            } else {
                sized
                    .background(.ultraThinMaterial, in: Circle())
                    .background(EqualTokens.Color.bgGlass.opacity(EqualTokens.Opacity.light), in: Circle())
                    .overlay(Circle().stroke(EqualTokens.Color.brandWhite.opacity(EqualTokens.Opacity.light),
                                             lineWidth: EqualTokens.Stroke.hairline))
            }
        }
    }
}

// DS component: Glass button
/// Glass button sizes: Equal AI 42 (⋮ menus, caller profile) and 48 (search close); Messages 44.
public struct EqualGlassButton: View {
    public enum Size: CaseIterable, Sendable {
        case equalAI42, equalAI48, messages44
        var diameter: CGFloat {
            switch self {
            case .equalAI42: return 42 // DS: no token (Glass button 42)
            case .equalAI48: return EqualTokens.Size.controlHeightRegular
            case .messages44: return EqualTokens.Size.controlHeightMedium
            }
        }
    }

    let icon: DSIcon
    let accessibilityLabel: String
    var size: Size
    var forcePressed: Bool
    let action: () -> Void
    @ScaledMetric(relativeTo: .body) private var glyph: CGFloat = 18 // DS: no token (glyph 18 semibold)

    public init(_ icon: DSIcon, accessibilityLabel: String, size: Size = .equalAI42, forcePressed: Bool = false,
                action: @escaping () -> Void) {
        self.icon = icon; self.accessibilityLabel = accessibilityLabel; self.size = size
        self.forcePressed = forcePressed; self.action = action
    }

    public var body: some View {
        Button(action: action) {
            Image(dsIcon: icon)
                .font(.system(size: size == .messages44 ? EqualTokens.Size.iconLarge : glyph, weight: .semibold))
                .foregroundStyle(EqualTokens.Color.textPrimary) // solid: never fade text or icons by hand (D21)
        }
        .buttonStyle(DSGlassButtonStyle(diameter: size.diameter, forcePressed: forcePressed))
        .accessibilityLabel(accessibilityLabel)
    }
}

// MARK: - Previews

private struct ButtonMatrix: View {
    var forcePressed = false
    var loading = false
    var disabled = false
    var body: some View {
        ScrollView {
            VStack(spacing: EqualTokens.Spacing.scaleCompact) {
                ForEach(EqualButtonVariant.allCases, id: \.self) { variant in
                    EqualButton(variant.rawValue.capitalized, variant: variant, fullWidth: true, loading: loading,
                                forcePressed: forcePressed) {}
                }
            }
            .disabled(disabled)
            .padding(EqualTokens.Spacing.layoutScreenMargin)
        }
        .background(EqualTokens.Color.bgPrimary)
    }
}

#Preview("Button · kinds · default") { ButtonMatrix() }
#Preview("Button · kinds · pressed") { ButtonMatrix(forcePressed: true) }
#Preview("Button · kinds · disabled") { ButtonMatrix(disabled: true) }
#Preview("Button · kinds · loading") { ButtonMatrix(loading: true) }
#Preview("Button · kinds · dark") { ButtonMatrix().preferredColorScheme(.dark) }

#Preview("Button · sizes") {
    VStack(spacing: EqualTokens.Spacing.scaleCompact) {
        ForEach(EqualButtonSize.allCases, id: \.self) { size in
            EqualButton("Continue", variant: .primary, size: size) {}
        }
        EqualButton("Share", variant: .outline, leadingIcon: .share) {}
        EqualButton("Next", variant: .primary, trailingIcon: .chevronForward) {}
    }
    .padding(EqualTokens.Spacing.layoutScreenMargin)
    .background(EqualTokens.Color.bgPrimary)
}

#Preview("PrimaryButtonStyle") {
    VStack(spacing: EqualTokens.Spacing.scaleCompact) {
        Button("Continue") {}.buttonStyle(PrimaryButtonStyle())
        Button("Try again") {}.buttonStyle(PrimaryButtonStyle(size: .small, kind: .tonal, fullWidth: false))
        Button("Saving") {}.buttonStyle(PrimaryButtonStyle(loading: true))
        Button("Not now") {}.buttonStyle(PrimaryButtonStyle(kind: .text))
    }
    .padding(EqualTokens.Spacing.layoutScreenMargin)
}

#Preview("Icon button · kinds × states") {
    VStack(spacing: EqualTokens.Spacing.scaleMedium) {
        ForEach(EqualIconButton.Kind.allCases, id: \.self) { kind in
            HStack(spacing: EqualTokens.Spacing.scaleMedium) {
                EqualIconButton(.edit, accessibilityLabel: "Edit", kind: kind) {}
                EqualIconButton(.edit, accessibilityLabel: "Edit", kind: kind, forcePressed: true) {}
                EqualIconButton(.edit, accessibilityLabel: "Edit", kind: kind, isSelected: true) {}
                EqualIconButton(.edit, accessibilityLabel: "Edit", kind: kind) {}.disabled(true)
            }
        }
        HStack(spacing: EqualTokens.Spacing.scaleMedium) {
            ForEach(EqualIconButton.Size.allCases, id: \.self) { size in
                EqualIconButton(.add, accessibilityLabel: "Add", kind: .control, size: size) {}
            }
        }
    }
    .padding(EqualTokens.Spacing.layoutScreenMargin)
    .background(EqualTokens.Color.bgPrimary)
}

#Preview("Glass button · sizes · pressed") {
    HStack(spacing: EqualTokens.Spacing.scaleLarge) {
        EqualGlassButton(.moreVertical, accessibilityLabel: "More", size: .equalAI42) {}
        EqualGlassButton(.close, accessibilityLabel: "Close search", size: .equalAI48) {}
        EqualGlassButton(.back, accessibilityLabel: "Back", size: .messages44) {}
        EqualGlassButton(.moreVertical, accessibilityLabel: "More", forcePressed: true) {}
    }
    .padding(EqualTokens.Spacing.scaleXl)
    .background(LinearGradient(colors: [EqualTokens.Color.brandLime, EqualTokens.Color.brandGreen],
                               startPoint: .leading, endPoint: .trailing))
}

#Preview("Glass button · dark") {
    HStack { EqualGlassButton(.moreVertical, accessibilityLabel: "More") {} }
        .padding(EqualTokens.Spacing.scaleXl)
        .background(EqualTokens.Color.bgPrimary)
        .preferredColorScheme(.dark)
}

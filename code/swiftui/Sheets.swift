//  Equal design system · component code for SwiftUI. This file lives in the design system repository at
//  code/swiftui/Sheets.swift. Change it there: every other copy (the equal-ds plugin keeps one) is synced from it.
//  Starter code built on the generated tokens: every `EqualTokens.*` name is in dist/ios/<Style>/EqualTokens.swift.
//  code/README.md says what else it needs. A `// DS component:` line names the component a view is the code for;
//  scripts/code_index.py reads those lines into code/index.json.
//
//  Sheets.swift · equal-ds SwiftUI reference kit
//
//  Bottom sheets (Equal AI sheet surface, Sheet action, Info sheet) and Dialog. Values are `EqualTokens.*`;
//  literals carry `// DS: no token`.

import SwiftUI

// MARK: - Bottom sheet

// DS component: none (the surface every bottom sheet sits on)
/// Equal AI sheet surface (DSSheetSurface): bg.sheet with 28 top corners and an optional close button
/// (xmark.circle.fill in text.secondary, 16 in). Every bottom sheet, both brands, every kind, is bg.sheet (D21).
/// Present it with `.equalSheet(isPresented:)`, which sets the system sheet's background and corner radius to the
/// same tokens. Layers on a sheet are bg.raised, with an edge. Old UI sheets have no grabber (D36), except the old
/// assistant chat sheet (the global MYA sheet).
public struct EqualBottomSheet<Content: View>: View {
    public enum Surface: Sendable { case plain, opaque }

    var surface: Surface
    var onClose: (() -> Void)?
    var closeLabel: String
    let content: Content

    @ScaledMetric(relativeTo: .title2) private var closeGlyph = EqualTokens.Size.iconLarge

    public init(surface: Surface = .plain, onClose: (() -> Void)? = nil, closeLabel: String = EqualKitStrings.close,
                @ViewBuilder content: () -> Content) {
        self.surface = surface; self.onClose = onClose; self.closeLabel = closeLabel; self.content = content()
    }

    // `surface` stays so existing callers compile; both cases are bg.sheet. color.component.sheet.plain and
    // color.component.sheet.opaque are deprecated (D21).
    var fill: Color { EqualTokens.Color.bgSheet }

    public var body: some View {
        content
            .frame(maxWidth: .infinity)
            .overlay(alignment: .topTrailing) {
                if let onClose {
                    Button(action: onClose) {
                        Image(dsIcon: .closeCircle)
                            .font(.system(size: closeGlyph))
                            .foregroundStyle(EqualTokens.Color.textSecondary) // an icon takes a text token (D21)
                            .frame(width: EqualTokens.Size.controlMinTapTarget, height: EqualTokens.Size.controlMinTapTarget)
                            .contentShape(Rectangle())
                    }
                    .buttonStyle(.plain)
                    .padding(EqualTokens.Spacing.scaleMedium - (EqualTokens.Size.controlMinTapTarget - closeGlyph) / 2)
                    .accessibilityLabel(closeLabel)
                }
            }
            .background(fill, in: UnevenRoundedRectangle(topLeadingRadius: EqualTokens.Radius.layoutSheet,
                                                         topTrailingRadius: EqualTokens.Radius.layoutSheet,
                                                         style: .continuous))
    }
}

// MARK: - Sheet close (D23)

// DS component: Sheet close
/// Sheet close (DS 2.6.0, D23): the one close control for content sheets (lists, pickers, share, info without
/// actions), both apps. A 16 close glyph in text.primary, in a 32 circle (control/height-small) on bg.raised with a
/// stroke.medium edge, inside a 44 tap area; trailing, 16 from the top and side. Decision sheets have none: they
/// close by swipe and their Text way out (D22). No Cancel or Done text in a sheet's toolbar.
public struct EqualSheetClose: View {
    var label: String
    let action: () -> Void

    public init(label: String = EqualKitStrings.close, action: @escaping () -> Void) { self.label = label; self.action = action }

    public var body: some View {
        Button(action: action) {
            Image(dsIcon: .close)
                .font(.system(size: EqualTokens.Size.iconSmall))
                .foregroundStyle(EqualTokens.Color.textPrimary)
                .frame(width: EqualTokens.Size.controlHeightSmall, height: EqualTokens.Size.controlHeightSmall)
                .background(EqualTokens.Color.bgRaised, in: Circle())
                .overlay(Circle().strokeBorder(EqualTokens.Color.strokeMedium, lineWidth: EqualTokens.Stroke.border))
                .frame(width: EqualTokens.Size.controlMinTapTarget, height: EqualTokens.Size.controlMinTapTarget)
                .contentShape(Rectangle())
        }
        .buttonStyle(.plain)
        .accessibilityLabel(label)
    }
}

/// How an Equal AI sheet sizes. iOS guidance: Equal AI sheets size to their content (`.fitted`, the default);
/// `.mediumLarge` gives the system medium / large detents for long or scrolling content.
public enum EqualSheetSizing: Sendable { case fitted, mediumLarge }

public extension View {
    /// Presents `content` as an Equal AI bottom sheet: bg.sheet background, layout.sheet corners, sized to its content
    /// by default (a `.height` detent measured from the content). Pass `sizing: .mediumLarge` for medium / large detents.
    func equalSheet<SheetContent: View>(isPresented: Binding<Bool>, sizing: EqualSheetSizing = .fitted,
                                        @ViewBuilder content: @escaping () -> SheetContent) -> some View {
        sheet(isPresented: isPresented) {
            EqualSheetContainer(sizing: sizing, content: content())
                .presentationCornerRadius(EqualTokens.Radius.layoutSheet)
                .presentationBackground(EqualTokens.Color.bgSheet)
        }
    }
}

private struct EqualSheetHeightKey: PreferenceKey {
    static let defaultValue: CGFloat = 0
    static func reduce(value: inout CGFloat, nextValue: () -> CGFloat) { value = max(value, nextValue()) }
}

/// Applies the detents: `.fitted` measures the content's ideal height and uses it as the only detent.
private struct EqualSheetContainer<Content: View>: View {
    let sizing: EqualSheetSizing
    let content: Content
    @State private var fittedHeight: CGFloat = 0

    var body: some View {
        switch sizing {
        case .mediumLarge:
            content.presentationDetents([.medium, .large])
        case .fitted:
            content
                .fixedSize(horizontal: false, vertical: true)
                .background(GeometryReader { proxy in
                    Color.clear.preference(key: EqualSheetHeightKey.self, value: proxy.size.height)
                })
                .onPreferenceChange(EqualSheetHeightKey.self) { fittedHeight = $0 }
                .frame(maxHeight: .infinity, alignment: .top)
                .presentationDetents(fittedHeight > 0 ? [.height(fittedHeight)] : [.medium])
        }
    }
}

// MARK: - Sheet action

// DS component: Sheet action · Old UI (partial: has the kinds from before D22: Outline is still called secondary, two removed kinds remain, and Primary has no Loading or Disabled state)
/// Sheet action · Old UI InfoSheetActionButton. Full-width capsule actions inside sheets (Callout 16, every capsule
/// kind 56 high = size.control.height-large, 14 at the sides and none above or below, optional 18 leading glyph). The
/// Text kind has no capsule and is 44 high (the min tap target). These are the only outline buttons in Equal AI.
public struct SheetAction: View {
    public enum Kind: String, CaseIterable, Sendable {
        /// button.primary, Bold label in text.on-action (80% + 0.95 on press).
        case primary
        /// bg.raised with a stroke.medium edge, SemiBold text.primary label (sheet-action.secondary is deprecated, D21).
        case secondary
        /// Underlined Callout SemiBold, no capsule, 44 high.
        case text
        /// #C50000 in both themes with a white Bold label.
        case destructive
        /// Action 12% fill + action edge (the shipped MutedContacts button; the DS Unmute sheet uses .primary).
        case outlinedPrimary
        /// #FF0000 12% + #FF0000 edge ("Revoke consent & log out").
        case outlinedError
    }

    let label: String
    var kind: Kind
    var icon: DSIcon?
    var forcePressed: Bool
    let action: () -> Void

    public init(_ label: String, kind: Kind = .primary, icon: DSIcon? = nil, forcePressed: Bool = false,
                action: @escaping () -> Void) {
        self.label = label; self.kind = kind; self.icon = icon; self.forcePressed = forcePressed; self.action = action
    }

    public var body: some View {
        Button(action: action) {
            HStack(spacing: EqualTokens.Spacing.scaleSmall) {
                if let icon { Image(dsIcon: icon).accessibilityHidden(true) }
                Text(label)
            }
        }
        .buttonStyle(SheetActionStyle(kind: kind, forcePressed: forcePressed))
        .accessibilityLabel(label)
    }

    struct SheetActionStyle: ButtonStyle {
        let kind: Kind
        let forcePressed: Bool
        @Environment(\.accessibilityReduceMotion) private var reduceMotion
        @ScaledMetric(relativeTo: .callout) private var glyph: CGFloat = 18 // DS: no token (18 leading glyph)

        private var fill: Color {
            switch kind {
            case .primary: return EqualTokens.Color.buttonPrimary
            case .secondary: return EqualTokens.Color.bgRaised
            case .text: return .clear
            case .destructive: return EqualTokens.Color.componentSheetActionDestructive
            case .outlinedPrimary: return EqualTokens.Color.componentSheetActionOutlinedTint
            case .outlinedError: return EqualTokens.Color.componentSheetActionDangerTint
            }
        }

        private var ink: Color {
            switch kind {
            case .primary: return EqualTokens.Color.textOnAction
            case .secondary, .text: return EqualTokens.Color.textPrimary
            case .destructive: return EqualTokens.Color.componentSheetActionOnDestructive
            case .outlinedPrimary: return EqualTokens.Color.textAction
            case .outlinedError: return EqualTokens.Color.componentSheetActionDanger
            }
        }

        private var edge: Color? {
            switch kind {
            case .secondary: return EqualTokens.Color.strokeMedium
            case .outlinedPrimary: return EqualTokens.Color.textAction
            case .outlinedError: return EqualTokens.Color.componentSheetActionDanger
            default: return nil
            }
        }

        private var style: EqualTokens.TextStyle {
            let base = EqualTokens.Text.scaleIosCalloutRegular
            switch kind {
            case .primary, .destructive: return base.with(weight: .bold)
            default: return base.with(weight: .semibold)
            }
        }

        func makeBody(configuration: Configuration) -> some View {
            let down = configuration.isPressed || forcePressed
            configuration.label
                .font(.system(size: glyph))
                .equalTextStyle(style)
                .underline(kind == .text)
                .foregroundStyle(ink)
                .padding(.horizontal, EqualTokens.Spacing.optical14)
                .frame(maxWidth: .infinity,
                       minHeight: kind == .text ? EqualTokens.Size.controlMinTapTarget : EqualTokens.Size.controlHeightLarge)
                .background(Capsule(style: .continuous).fill(fill))
                .overlay { if let edge { Capsule(style: .continuous).strokeBorder(edge, lineWidth: EqualTokens.Stroke.border) } }
                .contentShape(Capsule(style: .continuous))
                .opacity(down ? EqualTokens.Opacity.pressed : EqualTokens.Opacity.full)
                .scaleEffect(down && kind != .text && !reduceMotion ? EqualKitBrand.equalAI.pressedScale : 1)
                .animation(reduceMotion ? nil : .easeOut(duration: EqualTokens.Motion.durationQuick), value: down)
        }
    }
}

// MARK: - Info sheet

// DS component: Info sheet · Old UI
/// Info sheet · Old UI InfoSheet: an 80 3D illustration (120 for Unmute) 24 from the top, Title 2 SemiBold, optional
/// subtitle and body in Callout text.secondary (solid, D21), then the Sheet actions: primary 28 below, the second 16
/// below that, and 32 to the bottom. The second action is the Text way out unless you give it a kind (D22). Close is xmark.circle.fill 16 in. Kinds as shipped: Delete chat, Permission, Unmute,
/// Revoke consent.
public struct InfoSheet: View {
    public struct Action {
        public let label: String
        public let kind: SheetAction.Kind
        public let icon: DSIcon?
        public let forcePressed: Bool
        public let handler: () -> Void
        /// False when the caller gave no kind: the sheet then picks it by place (first action Primary, second Text, D22).
        let kindGiven: Bool
        /// kind: leave it out (nil) to take the kind of the place: Primary for the first action, Text for the second (D22).
        public init(_ label: String, kind: SheetAction.Kind? = nil, icon: DSIcon? = nil, forcePressed: Bool = false,
                    handler: @escaping () -> Void) {
            self.label = label; self.kind = kind ?? .primary; self.kindGiven = kind != nil
            self.icon = icon; self.forcePressed = forcePressed; self.handler = handler
        }
    }

    var art: Image?
    var artIcon: DSIcon?
    var largeArt: Bool
    let title: String
    var subtitle: String?
    var message: String?
    var primary: Action?
    var secondary: Action?
    var onClose: (() -> Void)?

    /// art: the 3D illustration (fills the art slot). artIcon: a stand-in glyph in text.secondary when there is no art
    /// (size.illustration.small in the 80 slot, size.illustration.medium in the 120 slot).
    public init(art: Image? = nil, artIcon: DSIcon? = nil, largeArt: Bool = false, title: String, subtitle: String? = nil,
                message: String? = nil, primary: Action? = nil, secondary: Action? = nil, onClose: (() -> Void)? = nil) {
        self.art = art; self.artIcon = artIcon; self.largeArt = largeArt; self.title = title; self.subtitle = subtitle; self.message = message
        self.primary = primary; self.secondary = secondary; self.onClose = onClose
    }

    @Environment(\.dynamicTypeSize) private var dynamicTypeSize

    private var artSize: CGFloat {
        largeArt ? EqualTokens.Size.illustrationLarge : 80 // DS: no token (Info sheet art 80)
    }

    public var body: some View {
        EqualBottomSheet(onClose: onClose) {
            VStack(spacing: 0) {
                if let art {
                    art.resizable().scaledToFit()
                        .frame(width: artSize, height: artSize)
                        .padding(.bottom, EqualTokens.Spacing.scaleMedium)
                        .accessibilityHidden(true)
                } else if let artIcon {
                    Image(dsIcon: artIcon).resizable().scaledToFit()
                        .frame(width: largeArt ? EqualTokens.Size.illustrationMedium : EqualTokens.Size.illustrationSmall,
                               height: largeArt ? EqualTokens.Size.illustrationMedium : EqualTokens.Size.illustrationSmall)
                        .foregroundStyle(EqualTokens.Color.textSecondary)
                        .frame(width: artSize, height: artSize)
                        .padding(.bottom, EqualTokens.Spacing.scaleMedium)
                        .accessibilityHidden(true)
                }
                VStack(spacing: EqualTokens.Spacing.scaleSmall) {
                    Text(title)
                        .equalTextStyle(EqualTokens.Text.scaleIosTitle2Emphasized.with(weight: .semibold))
                        .foregroundStyle(EqualTokens.Color.textPrimary)
                        .accessibilityAddTraits(.isHeader)
                    if let subtitle {
                        Text(subtitle).equalTextStyle(EqualTokens.Text.scaleIosCalloutRegular)
                            .foregroundStyle(EqualTokens.Color.textSecondary)
                    }
                    if let message {
                        Text(message).equalTextStyle(EqualTokens.Text.scaleIosCalloutRegular)
                            .foregroundStyle(EqualTokens.Color.textSecondary)
                    }
                }
                .multilineTextAlignment(.center)
                if let primary {
                    SheetAction(primary.label, kind: primary.kind, icon: primary.icon, forcePressed: primary.forcePressed,
                                action: primary.handler)
                        .padding(.top, EqualTokens.Spacing.optical28)
                }
                if let secondary {
                    SheetAction(secondary.label, kind: secondary.kindGiven ? secondary.kind : .text, icon: secondary.icon, forcePressed: secondary.forcePressed,
                                action: secondary.handler)
                        .padding(.top, EqualTokens.Spacing.scaleMedium)
                }
            }
            .padding(.horizontal, EqualTokens.Spacing.layoutSheetMargin)
            .padding(.top, EqualTokens.Spacing.scaleLarge)
            .padding(.bottom, EqualTokens.Spacing.scaleXl)
        }
    }
}

public extension InfoSheet {
    /// Info sheet · Old UI, Kind=Unmute (MutedContactsView): unmutes a muted caller. 120 art (stand-in: the mute
    /// glyph, speaker.slash.fill), "Unmute <name>?", the body "You'll start receiving calls from this caller again.", and
    /// ONE primary Sheet action "Unmute" (no secondary; the close dismisses). Pressed: opacity.pressed and 0.95 scale.
    /// Strings default to `equal.sheet.unmute.title` / `.body` / `.action` in the EqualKit table.
    static func unmute(name: String, title: String? = nil, message: String = EqualKitStrings.unmuteBody,
                       actionLabel: String = EqualKitStrings.unmuteAction, art: Image? = nil, pressed: Bool = false,
                       onUnmute: @escaping () -> Void, onClose: @escaping () -> Void) -> InfoSheet {
        InfoSheet(art: art, artIcon: .mute, largeArt: true, title: title ?? EqualKitStrings.unmuteTitle(name),
                  message: message,
                  primary: .init(actionLabel, kind: .primary, forcePressed: pressed, handler: onUnmute), onClose: onClose)
    }
}

// MARK: - Dialog

// DS component: Dialog
/// Dialog · Equal AI ModalDialog. A centred card over the bg.overlay scrim (every sheet and dialog scrim, D21):
/// bg.surface with a stroke.subtle edge, radius layout.sheet 28, max width 360, 32 from the screen edges, Elevation
/// level3. Padding 20 above, 24 at the sides, 0 below (20 below when there is no second action); 8 between title and
/// description; the actions 24 below the text, the main action Large with the Text way out straight under it (no gap).
/// A close x sits at the top trailing corner: a 16 glyph in text.secondary, its box 16 from the top and trailing
/// edges, a 44 tap area; it calls `onCancel` (`showClose: false` hides it, `closeLabel` names it). Keep the dialog for
/// destructive or irreversible choices. Android: Material AlertDialog with these values.
public struct EqualDialog: View {
    let title: String
    var message: String?
    let confirmLabel: String
    var confirmVariant: EqualButtonVariant
    var cancelLabel: String?
    let onConfirm: () -> Void
    var onCancel: (() -> Void)?
    var showClose: Bool
    var closeLabel: String

    @ScaledMetric(relativeTo: .body) private var closeGlyph = EqualTokens.Size.iconSmall

    public init(title: String, message: String? = nil, confirmLabel: String, confirmVariant: EqualButtonVariant = .destructive,
                cancelLabel: String? = EqualKitStrings.cancel, onConfirm: @escaping () -> Void, onCancel: (() -> Void)? = nil,
                showClose: Bool = true, closeLabel: String = EqualKitStrings.close) {
        self.title = title; self.message = message; self.confirmLabel = confirmLabel; self.confirmVariant = confirmVariant
        self.cancelLabel = cancelLabel; self.onConfirm = onConfirm; self.onCancel = onCancel
        self.showClose = showClose; self.closeLabel = closeLabel
    }

    public var body: some View {
        ZStack {
            EqualTokens.Color.bgOverlay
                .ignoresSafeArea()
                .onTapGesture { onCancel?() }
                .accessibilityHidden(true)
            VStack(spacing: EqualTokens.Spacing.scaleLarge) {
                VStack(spacing: EqualTokens.Spacing.scaleSmall) {
                    Text(title)
                        .equalTextStyle(EqualTokens.Text.roleSheetTitle)
                        .foregroundStyle(EqualTokens.Color.textPrimary)
                        // Room (24) so the title clears the close; on both sides because the title is centred here.
                        .padding(.horizontal, showClose ? EqualTokens.Spacing.scaleLarge : 0)
                        .accessibilityAddTraits(.isHeader)
                    if let message {
                        Text(message)
                            .equalTextStyle(EqualTokens.Text.roleDescription)
                            .foregroundStyle(EqualTokens.Color.textSecondary)
                    }
                }
                .multilineTextAlignment(.center)
                VStack(spacing: 0) { // the Text way out sits straight under the main action
                    EqualButton(confirmLabel, variant: confirmVariant, size: .large, fullWidth: true, action: onConfirm)
                    if let cancelLabel {
                        EqualButton(cancelLabel, variant: .text, size: .large, fullWidth: true) { onCancel?() }
                    }
                }
            }
            .padding(.horizontal, EqualTokens.Spacing.scaleLarge)
            .padding(.top, EqualTokens.Spacing.scaleComfortable)
            .padding(.bottom, cancelLabel == nil ? EqualTokens.Spacing.scaleComfortable : 0) // the Text action closes the card
            .frame(maxWidth: 360) // DS: no token (dialog max width 360)
            .overlay(alignment: .topTrailing) {
                if showClose {
                    Button { onCancel?() } label: {
                        Image(dsIcon: .close) // the plain x, not the circle
                            .resizable().scaledToFit().frame(width: closeGlyph, height: closeGlyph)
                            .foregroundStyle(EqualTokens.Color.textSecondary) // an icon on its own takes a text token (D21)
                            .frame(width: EqualTokens.Size.controlMinTapTarget, height: EqualTokens.Size.controlMinTapTarget)
                            .contentShape(Rectangle())
                    }
                    .buttonStyle(PressFade())
                    .accessibilityLabel(closeLabel)
                    // The 16 glyph box sits 16 from the top and trailing edges; the 44 tap area reaches 14 past it.
                    .padding(EqualTokens.Spacing.scaleMedium - (EqualTokens.Size.controlMinTapTarget - EqualTokens.Size.iconSmall) / 2)
                }
            }
            .background(EqualTokens.Color.bgSurface,
                        in: RoundedRectangle(cornerRadius: EqualTokens.Radius.layoutSheet, style: .continuous))
            .overlay(RoundedRectangle(cornerRadius: EqualTokens.Radius.layoutSheet, style: .continuous)
                .strokeBorder(EqualTokens.Color.strokeSubtle, lineWidth: EqualTokens.Stroke.border))
            .equalShadow(EqualTokens.Elevation.level3)
            .padding(.horizontal, EqualTokens.Spacing.scaleXl)
            .accessibilityElement(children: .contain)
            .accessibilityAddTraits(.isModal)
        }
    }
}

// MARK: - Previews

#Preview("Sheet action · kinds") {
    VStack(spacing: EqualTokens.Spacing.scaleMedium) {
        ForEach(SheetAction.Kind.allCases, id: \.self) { kind in
            SheetAction("Open settings", kind: kind, icon: kind == .destructive ? .delete : nil) {}
        }
        SheetAction("Open settings (pressed)", forcePressed: true) {}
    }
    .padding(EqualTokens.Spacing.layoutSheetMargin)
    .background(EqualTokens.Color.bgSheet)
}

#Preview("Sheet action · dark") {
    VStack(spacing: EqualTokens.Spacing.scaleMedium) {
        ForEach(SheetAction.Kind.allCases, id: \.self) { SheetAction("Unmute", kind: $0) {} }
    }
    .padding(EqualTokens.Spacing.layoutSheetMargin)
    .background(EqualTokens.Color.bgSheet)
    .preferredColorScheme(.dark)
}

#Preview("Info sheet · Delete chat") {
    VStack { Spacer()
        InfoSheet(art: Image(dsIcon: .delete), title: "Delete this chat?",
                  message: "The chat and its summary will be removed from this phone.",
                  primary: .init("Delete", kind: .destructive, icon: .delete) {},
                  secondary: .init("Cancel") {}, onClose: {})
    }
    .background(EqualTokens.Color.bgOverlay)
}

#Preview("Info sheet · Permission") {
    VStack { Spacer()
        InfoSheet(art: Image(dsIcon: .notification), title: "Notification permission required",
                  subtitle: "So you hear about every call",
                  message: "Turn on notifications in Settings to get call summaries.",
                  primary: .init("Open settings", kind: .primary) {}, onClose: {})
    }
    .background(EqualTokens.Color.bgOverlay)
}

#Preview("Info sheet · Unmute") {
    VStack { Spacer()
        InfoSheet.unmute(name: "Ravi", onUnmute: {}, onClose: {})
    }
    .background(EqualTokens.Color.bgOverlay)
}

#Preview("Info sheet · Unmute · pressed · dark") {
    VStack { Spacer()
        InfoSheet.unmute(name: "Ravi", pressed: true, onUnmute: {}, onClose: {})
    }
    .background(EqualTokens.Color.bgOverlay)
    .preferredColorScheme(.dark)
}

#Preview("Info sheet · Revoke consent · dark") {
    VStack { Spacer()
        InfoSheet(art: Image(dsIcon: .shield), title: "Revoke consent?",
                  message: "Equal will stop learning from your calls and log you out.",
                  primary: .init("Revoke consent & log out", kind: .outlinedError) {},
                  secondary: .init("Keep consent", kind: .text) {}, onClose: {})
    }
    .background(EqualTokens.Color.bgOverlay)
    .preferredColorScheme(.dark)
}

#Preview("Dialog") {
    EqualDialog(title: "Delete this recording?",
                message: "The recording and its summary will be removed from this phone.",
                confirmLabel: "Delete", onConfirm: {}, onCancel: {})
}

#Preview("Dialog · no secondary · dark") {
    EqualDialog(title: "Delete this recording?", message: "This can't be undone.",
                confirmLabel: "Delete", cancelLabel: nil, onConfirm: {})
        .preferredColorScheme(.dark)
}

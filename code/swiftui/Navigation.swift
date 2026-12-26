//  Equal design system · component code for SwiftUI. This file lives in the design system repository at
//  code/swiftui/Navigation.swift. Change it there: every other copy (the equal-ds plugin keeps one) is synced from it.
//  Starter code built on the generated tokens: every `EqualTokens.*` name is in dist/ios/<Style>/EqualTokens.swift.
//  code/README.md says what else it needs. A `// DS component:` line names the component a view is the code for;
//  scripts/code_index.py reads those lines into code/index.json.
//
//  Navigation.swift · equal-ds SwiftUI reference kit
//
//  Top bar (Old UI), Tab bar (Old UI) and the Equal button that floats beside it. Values are `EqualTokens.*`;
//  literals carry `// DS: no token`.

import SwiftUI

// MARK: - Top bar

// DS component: Top bar (Old UI)
/// Top bar · Equal AI. In the app this is the native navigation bar with an inline title
/// (`.toolbarTitleDisplayMode(.inline)`, `.tint(EqualTokens.Color.textAction)`); prefer that inside a NavigationStack.
/// This view draws the same bar for custom hosts (sheets, full-screen covers): height platform.top-bar.height 44,
/// bg.primary, the title centred in Apple's inline navigation title (17/22 SemiBold = text.scale-ios.body.emphasized;
/// text.role.appBarTitle is Android only), back chevron and up to one trailing icon in text.action, each a 44 tap target.
/// Android follows iOS: the same 44 bar with a centred title.
public struct TopBar: View {
    public struct Trailing {
        public let icon: DSIcon
        public let accessibilityLabel: String
        public let action: () -> Void
        public init(_ icon: DSIcon, accessibilityLabel: String, action: @escaping () -> Void) {
            self.icon = icon; self.accessibilityLabel = accessibilityLabel; self.action = action
        }
    }

    let title: String
    var onBack: (() -> Void)?
    var trailing: Trailing?
    var showsDivider: Bool
    var backLabel: String

    @ScaledMetric(relativeTo: .body) private var glyph = EqualTokens.Size.iconMedium

    public init(_ title: String, onBack: (() -> Void)? = nil, backLabel: String = EqualKitStrings.back, trailing: Trailing? = nil,
                showsDivider: Bool = false) {
        self.title = title; self.onBack = onBack; self.backLabel = backLabel; self.trailing = trailing; self.showsDivider = showsDivider
    }

    public var body: some View {
        ZStack {
            Text(title)
                .equalTextStyle(EqualTokens.Text.scaleIosBodyEmphasized)
                .foregroundStyle(EqualTokens.Color.textPrimary)
                .lineLimit(1)
                .padding(.horizontal, EqualTokens.Size.controlMinTapTarget + EqualTokens.Spacing.scaleSmall)
                .accessibilityAddTraits(.isHeader)
            HStack(spacing: 0) {
                if let onBack {
                    barButton(.back, label: backLabel, action: onBack)
                }
                Spacer(minLength: 0)
                if let trailing {
                    barButton(trailing.icon, label: trailing.accessibilityLabel, action: trailing.action)
                }
            }
            .padding(.horizontal, EqualTokens.Spacing.scaleXs)
        }
        .frame(height: EqualTokens.Platform.topBarHeight)
        .frame(maxWidth: .infinity)
        .background(EqualTokens.Color.bgPrimary)
        .overlay(alignment: .bottom) {
            if showsDivider {
                Rectangle().fill(EqualTokens.Color.strokeMedium).frame(height: EqualTokens.Stroke.hairline)
            }
        }
    }

    private func barButton(_ icon: DSIcon, label: String, action: @escaping () -> Void) -> some View {
        Button(action: action) {
            Image(dsIcon: icon)
                .font(.system(size: glyph, weight: .semibold))
                .foregroundStyle(EqualTokens.Color.textAction)
                .frame(width: EqualTokens.Size.controlMinTapTarget, height: EqualTokens.Size.controlMinTapTarget)
                .contentShape(Rectangle())
        }
        .buttonStyle(PressFade())
        .accessibilityLabel(label)
    }
}

// MARK: - Equal button

// DS component: Equal button (Old UI) (partial: draws a stand-in for the Equal button art)
/// Equal button (Old UI) · GlobalMYAButton. The assistant avatar art in a 70 box, floating to the right of the tab
/// pill. Tap opens the hub; hold starts a voice note (heavy haptic). Same API shape as the app's GlobalMYAButton
/// (size, canHoldToTalk, onTap, onHoldBegan, onHoldEnded(cancelled:), onCancelArmedChanged).
///
/// Art: the kit has no AvatarAssistant raster, so it draws a stand-in: the 70 box holds a 56 disc with the art's own
/// gradient, top to bottom (#76E136 → #00B140 in light, #5ACE31 → #BAFF29 in dark; raw feature art), the toast shadow
/// on the disc and the Equal six-dot mark 20 wide in text.on-action. Swap `art` for `Image(.Avatar.assistant)` in the app.
public struct EqualTabButton: View {
    /// GlobalMYAButton size (MainTabView globalMYAButtonSize). The Navigation page says 72; the code ships 70.
    public static let defaultSize: CGFloat = 70 // DS: no token (Equal button 70)

    var size: CGFloat
    var canHoldToTalk: Bool
    var art: Image?
    let onTap: () -> Void
    var onHoldBegan: () -> Void
    var onHoldEnded: (_ cancelled: Bool) -> Void
    var onCancelArmedChanged: (Bool) -> Void
    var accessibilityName: String
    var accessibilityHintText: String

    @State private var pressing = false
    @State private var fired = false
    @State private var cancelArmed = false
    @State private var holdTask: Task<Void, Never>?
    @State private var hapticTrigger = 0
    @Environment(\.accessibilityReduceMotion) private var reduceMotion
    @Environment(\.colorScheme) private var colorScheme

    public init(size: CGFloat = EqualTabButton.defaultSize, canHoldToTalk: Bool = true, art: Image? = nil,
                onTap: @escaping () -> Void, onHoldBegan: @escaping () -> Void = {},
                onHoldEnded: @escaping (_ cancelled: Bool) -> Void = { _ in },
                onCancelArmedChanged: @escaping (Bool) -> Void = { _ in },
                accessibilityName: String = EqualKitStrings.equalName, accessibilityHint: String = EqualKitStrings.equalButtonHint) {
        self.accessibilityName = accessibilityName; self.accessibilityHintText = accessibilityHint
        self.size = size; self.canHoldToTalk = canHoldToTalk; self.art = art; self.onTap = onTap
        self.onHoldBegan = onHoldBegan; self.onHoldEnded = onHoldEnded; self.onCancelArmedChanged = onCancelArmedChanged
    }

    public var body: some View {
        face
            .frame(width: size, height: size)
            .scaleEffect(pressing && !reduceMotion ? EqualKitBrand.equalAI.pressedScale : 1)
            .animation(reduceMotion ? nil : .spring(response: EqualTokens.Motion.springSnappyResponse), value: pressing)
            .frame(minWidth: EqualTokens.Size.controlMinTapTarget, minHeight: EqualTokens.Size.controlMinTapTarget)
            .contentShape(Circle())
            .gesture(pressGesture)
            .sensoryFeedback(.impact(weight: .heavy), trigger: hapticTrigger)
            .accessibilityElement(children: .ignore)
            .accessibilityLabel(accessibilityName)
            .accessibilityAddTraits(.isButton)
            // VoiceOver cannot hold a press: it gets the hub, where the composer is accessible.
            .accessibilityHint(accessibilityHintText)
            .accessibilityAction(.default, onTap)
    }

    @ViewBuilder private var face: some View {
        if let art {
            art.resizable().scaledToFit()
                .equalShadow(EqualTokens.Elevation.toast)
        } else {
            let disc = size * 56 / 70 // DS: no token (the 56 disc inside the 70 art)
            let mark = size * 20 / 70 // DS: no token (the Equal mark 20 wide)
            Circle()
                .fill(LinearGradient(colors: colorScheme == .dark
                                        ? [Color(composerHex: 0x5ACE31), Color(composerHex: 0xBAFF29)] // DS: no token (Equal button art, AvatarAssistant dark)
                                        : [Color(composerHex: 0x76E136), Color(composerHex: 0x00B140)], // DS: no token (Equal button art, AvatarAssistant light)
                                     startPoint: .top, endPoint: .bottom))
                .frame(width: disc, height: disc)
                .equalShadow(EqualTokens.Elevation.toast)
                .overlay {
                    EqualGlyph().foregroundStyle(EqualTokens.Color.textOnAction) // a glyph takes a text token
                        .frame(width: mark, height: mark * 18.1504 / 20.71) // DS: no token (glyph aspect)
                }
        }
    }

    /// Tap on a quick release; hold fires after motion.duration.fast (150 ms, the app's arm threshold).
    /// Sliding off the button arms cancel.
    private var pressGesture: some Gesture {
        DragGesture(minimumDistance: 0)
            .onChanged { value in
                if !pressing {
                    pressing = true; fired = false
                    guard canHoldToTalk else { return }
                    holdTask = Task {
                        try? await Task.sleep(for: .seconds(EqualTokens.Motion.durationFast))
                        guard !Task.isCancelled else { return }
                        fired = true; hapticTrigger += 1; onHoldBegan()
                    }
                }
                if fired {
                    let off = abs(value.translation.width) > size || abs(value.translation.height) > size
                    if off != cancelArmed { cancelArmed = off; onCancelArmedChanged(off) }
                }
            }
            .onEnded { _ in
                holdTask?.cancel(); holdTask = nil
                if fired { onHoldEnded(cancelArmed) } else { onTap() }
                pressing = false; fired = false
                if cancelArmed { cancelArmed = false; onCancelArmedChanged(false) }
            }
    }
}

// MARK: - Tab bar

// DS component: Tab bar (Old UI)
/// Tab bar · Equal AI MainTabView: a floating capsule that hugs its two tabs, Chats (chat ↔ chat.fill when selected)
/// and You (your avatar), with the Equal button 16 to its right; the pair is centred in a 70-high row. No bar
/// background and no top hairline.
///
/// Pill: 4 of padding all round, tabs 89 × 54 and 4 apart (so the pill is 190 × 62); fill.control in light and bg.glass
/// in dark over the material, a hairline stroke.subtle edge, Elevation level2. The selected tab sits on its own capsule
/// chip of fill.subtle and is text.action; an unselected tab is text.primary. Icon 24, micro label, 2 apart. You: the
/// avatar when one is given, else a 24 circle of fill.medium with the person glyph (12) in text.secondary; selected, it
/// gets a 1.5 text.action ring.
///
/// On iOS 26 the app uses the native TabView (Liquid Glass bar); this view draws the bar for hosts that draw their own.
public struct EqualTabBar: View {
    public enum Tab: String, CaseIterable, Sendable { case chats, you }

    @Binding var selection: Tab
    var avatar: Image?
    var onEqualTap: () -> Void
    var onEqualHoldBegan: () -> Void
    var onEqualHoldEnded: (_ cancelled: Bool) -> Void
    var chatsTitle: String
    var youTitle: String

    @ScaledMetric(relativeTo: .body) private var glyph = EqualTokens.Size.iconLarge
    @Environment(\.colorScheme) private var colorScheme

    public init(selection: Binding<Tab>, avatar: Image? = nil, onEqualTap: @escaping () -> Void,
                onEqualHoldBegan: @escaping () -> Void = {}, onEqualHoldEnded: @escaping (_ cancelled: Bool) -> Void = { _ in },
                chatsTitle: String = EqualKitStrings.tabChats, youTitle: String = EqualKitStrings.tabYou) {
        self.chatsTitle = chatsTitle; self.youTitle = youTitle
        self._selection = selection; self.avatar = avatar; self.onEqualTap = onEqualTap
        self.onEqualHoldBegan = onEqualHoldBegan; self.onEqualHoldEnded = onEqualHoldEnded
    }

    public var body: some View {
        HStack(alignment: .center, spacing: EqualTokens.Spacing.scaleMedium) {
            pill
            EqualTabButton(onTap: onEqualTap, onHoldBegan: onEqualHoldBegan, onHoldEnded: onEqualHoldEnded)
        }
        .frame(height: EqualTabButton.defaultSize) // DS: no token (tab row 70, the Equal button's box)
        .frame(maxWidth: .infinity) // the pair is centred; no bar background, no top hairline
    }

    /// The capsule that hugs the two tabs.
    private var pill: some View {
        HStack(spacing: EqualTokens.Spacing.scaleXs) {
            tabItem(.chats, title: chatsTitle) {
                Image(dsIcon: selection == .chats ? .chatFill : .chat).font(.system(size: glyph))
                    .frame(width: glyph, height: glyph)
            }
            tabItem(.you, title: youTitle) {
                Group {
                    if let avatar {
                        avatar.resizable().scaledToFill()
                    } else {
                        Image(dsIcon: .person).font(.system(size: EqualTokens.Size.iconXs))
                            .foregroundStyle(EqualTokens.Color.textSecondary)
                            .frame(maxWidth: .infinity, maxHeight: .infinity)
                            .background(EqualTokens.Color.fillMedium) // the neutral placeholder as Figma draws it
                    }
                }
                .frame(width: EqualTokens.Size.avatarXs, height: EqualTokens.Size.avatarXs)
                .clipShape(Circle())
                .overlay {
                    if selection == .you {
                        Circle().stroke(EqualTokens.Color.textAction, lineWidth: EqualTokens.Stroke.selection)
                            .padding(-EqualTokens.Stroke.selection / 2) // the ring sits outside the avatar
                    }
                }
            }
        }
        .padding(EqualTokens.Spacing.scaleXs)
        .background(colorScheme == .dark ? EqualTokens.Color.bgGlass : EqualTokens.Color.fillControl, in: Capsule(style: .continuous))
        .background(.ultraThinMaterial, in: Capsule(style: .continuous))
        .overlay(Capsule(style: .continuous).strokeBorder(EqualTokens.Color.strokeSubtle, lineWidth: EqualTokens.Stroke.hairline))
        .equalShadow(EqualTokens.Elevation.level2)
    }

    private func tabItem<Icon: View>(_ tab: Tab, title: String, @ViewBuilder icon: () -> Icon) -> some View {
        let selected = selection == tab
        return Button { selection = tab } label: {
            VStack(spacing: EqualTokens.Spacing.scaleXxs) {
                icon()
                Text(title).equalTextStyle(EqualTokens.Text.roleMicro)
            }
            .foregroundStyle(selected ? EqualTokens.Color.textAction : EqualTokens.Color.textPrimary)
            .frame(width: 89, height: 54) // DS: no token (tab 89 × 54; with 4 around, a 190 × 62 pill)
            .background { if selected { Capsule(style: .continuous).fill(EqualTokens.Color.fillSubtle) } } // the selected tab sits on its chip
            .contentShape(Capsule(style: .continuous))
        }
        .buttonStyle(.plain)
        .accessibilityElement(children: .ignore)
        .accessibilityLabel(title)
        .accessibilityAddTraits(selected ? [.isButton, .isSelected] : .isButton)
    }
}

// MARK: - Previews

#Preview("Top bar · back + trailing") {
    VStack(spacing: EqualTokens.Spacing.scaleMedium) {
        TopBar("Call preferences", onBack: {}, trailing: .init(.info, accessibilityLabel: "About call preferences") {})
        TopBar("Settings", onBack: {})
        TopBar("Chats", trailing: .init(.search, accessibilityLabel: "Search") {}, showsDivider: true)
    }
    .background(EqualTokens.Color.bgPrimary)
}

#Preview("Top bar · dark") {
    TopBar("Call preferences", onBack: {}, trailing: .init(.info, accessibilityLabel: "About") {})
        .preferredColorScheme(.dark)
}

#Preview("Tab bar · Chats selected") {
    struct Demo: View {
        @State var tab = EqualTabBar.Tab.chats
        var body: some View {
            VStack { Spacer(); EqualTabBar(selection: $tab, onEqualTap: {}) }
                .background(EqualTokens.Color.bgPrimary)
        }
    }
    return Demo()
}

#Preview("Tab bar · You selected · dark") {
    VStack { Spacer(); EqualTabBar(selection: .constant(.you), onEqualTap: {}) }
        .background(EqualTokens.Color.bgPrimary)
        .preferredColorScheme(.dark)
}

#Preview("Equal button") {
    HStack(spacing: EqualTokens.Spacing.scaleXl) {
        EqualTabButton(onTap: {})
        EqualTabButton(onTap: {}).preferredColorScheme(.dark)
    }
    .padding(EqualTokens.Spacing.scaleXl)
    .background(EqualTokens.Color.bgPrimary)
}

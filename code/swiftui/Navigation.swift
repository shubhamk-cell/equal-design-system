//  Equal design system · component code for SwiftUI. This file lives in the design system repository at
//  code/swiftui/Navigation.swift. Change it there: every other copy (the equal-ds plugin keeps one) is synced from it.
//  Starter code built on the generated tokens: every `EqualTokens.*` name is in dist/ios/<Style>/EqualTokens.swift.
//  code/README.md says what else it needs. A `// DS component:` line names the component a view is the code for;
//  scripts/code_index.py reads those lines into code/index.json.
//
//  Navigation.swift · equal-ds SwiftUI reference kit
//
//  Top bar (Old UI), Tab bar (Old UI) and the Equal button that floats on it. Values are `EqualTokens.*`;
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
/// Equal button (Old UI) · GlobalMYAButton. The assistant avatar art at 70 with the toast shadow, floating on the tab
/// bar row. Tap opens the hub; hold starts a voice note (heavy haptic). Same API shape as the app's GlobalMYAButton
/// (size, canHoldToTalk, onTap, onHoldBegan, onHoldEnded(cancelled:), onCancelArmedChanged).
///
/// Art: the kit has no AvatarAssistant raster, so it draws a stand-in: DSGradient.brand (lime → green, composed from
/// colour tokens) with the Equal six-dot glyph. Swap `art` for `Image(.Avatar.assistant)` in the app.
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
            .equalShadow(EqualTokens.Elevation.toast)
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
        } else {
            Circle()
                .fill(LinearGradient(colors: [EqualTokens.Color.brandLime, EqualTokens.Color.brandGreen],
                                     startPoint: .topLeading, endPoint: .bottomTrailing))
                .overlay {
                    EqualGlyph().foregroundStyle(EqualTokens.Color.textOnSecondary) // a glyph takes a text token
                        .frame(width: size * 0.42, height: size * 0.42 * 18.1504 / 20.71) // DS: no token (glyph .42, aspect)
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
/// Tab bar · Equal AI MainTabView: two tabs, Chats (chat ↔ chat.fill when selected) and You (your avatar). Selected
/// tint text.action, unselected text.primary, micro labels. The Equal button floats beside it.
///
/// On iOS 26 the app uses the native TabView (Liquid Glass bar) with the Equal button 20 in from the right edge;
/// before iOS 26 it is the classic 49 row with the button in the gap between the tabs. This view draws the classic
/// row on bg.glass with Elevation level2, for hosts that draw their own bar.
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

    public init(selection: Binding<Tab>, avatar: Image? = nil, onEqualTap: @escaping () -> Void,
                onEqualHoldBegan: @escaping () -> Void = {}, onEqualHoldEnded: @escaping (_ cancelled: Bool) -> Void = { _ in },
                chatsTitle: String = EqualKitStrings.tabChats, youTitle: String = EqualKitStrings.tabYou) {
        self.chatsTitle = chatsTitle; self.youTitle = youTitle
        self._selection = selection; self.avatar = avatar; self.onEqualTap = onEqualTap
        self.onEqualHoldBegan = onEqualHoldBegan; self.onEqualHoldEnded = onEqualHoldEnded
    }

    public var body: some View {
        HStack(alignment: .center, spacing: EqualTokens.Spacing.scaleMedium) {
            tabItem(.chats, title: chatsTitle) {
                Image(dsIcon: selection == .chats ? .chatFill : .chat).font(.system(size: glyph))
            }
            EqualTabButton(onTap: onEqualTap, onHoldBegan: onEqualHoldBegan, onHoldEnded: onEqualHoldEnded)
                .offset(y: -EqualTokens.Spacing.scaleMedium) // floats above the row
            tabItem(.you, title: youTitle) {
                Group {
                    if let avatar {
                        avatar.resizable().scaledToFill()
                    } else {
                        Image(dsIcon: .person).font(.system(size: EqualTokens.Size.iconSmall))
                            .foregroundStyle(EqualTokens.Color.textSecondary)
                            .frame(maxWidth: .infinity, maxHeight: .infinity)
                            .background(EqualTokens.Color.bgFill) // neutral well (D21)
                    }
                }
                .frame(width: glyph, height: glyph)
                .clipShape(Circle())
                .overlay(Circle().strokeBorder(selection == .you ? EqualTokens.Color.textAction : EqualTokens.Color.strokeSubtle,
                                               lineWidth: selection == .you ? EqualTokens.Stroke.medium : EqualTokens.Stroke.border))
            }
        }
        .padding(.horizontal, EqualTokens.Spacing.scaleMedium)
        .frame(height: EqualTokens.Platform.tabBarHeight)
        .frame(maxWidth: .infinity)
        .background(.ultraThinMaterial)
        .background(EqualTokens.Color.bgGlass)
        .overlay(alignment: .top) {
            Rectangle().fill(EqualTokens.Color.strokeSubtle).frame(height: EqualTokens.Stroke.hairline)
        }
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
            .frame(maxWidth: .infinity, minHeight: EqualTokens.Size.controlMinTapTarget)
            .contentShape(Rectangle())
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

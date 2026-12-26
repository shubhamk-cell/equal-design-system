//  Equal design system · component code for SwiftUI. This file lives in the design system repository at
//  code/swiftui/Feedback.swift. Change it there: every other copy (the equal-ds plugin keeps one) is synced from it.
//  Starter code built on the generated tokens: every `EqualTokens.*` name is in dist/ios/<Style>/EqualTokens.swift.
//  code/README.md says what else it needs. A `// DS component:` line names the component a view is the code for;
//  scripts/code_index.py reads those lines into code/index.json.
//
//  Feedback.swift · equal-ds SwiftUI reference kit
//
//  Toast, Empty state, Error view, Error screen, Spinner, Skeleton, Progress bar. Values are `EqualTokens.*`;
//  literals carry `// DS: no token`.

import SwiftUI

// MARK: - Toast

// DS component: Toast · Old UI
/// Toast · Old UI DSToast. A capsule that rises from the bottom of its screen (16 sides, 20 above the bottom), stays
/// 2.5 s and fades (0.3 s ease-in-out). Padding 20 × 14, gap 8: a 14 SF glyph (medium) and Footnote Medium, both white,
/// max 2 lines. Elevation toast. Default: the dark capsule with the screen's glyph (falls back to trash, as shipped);
/// Success: checkmark.circle.fill; Error: toast.error + xmark.circle.fill.
public struct EqualToast: View {
    public enum Style: Equatable, Sendable { case `default`(DSIcon?), success, error }

    let message: String
    var style: Style
    @ScaledMetric(relativeTo: .footnote) private var glyph: CGFloat = 14 // DS: no token (14 SF glyph)

    public init(_ message: String, style: Style = .default(nil)) { self.message = message; self.style = style }

    private var icon: DSIcon {
        switch style {
        case .default(let icon): return icon ?? .delete
        case .success: return .doneAll
        case .error: return .closeCircle
        }
    }

    public var body: some View {
        HStack(spacing: EqualTokens.Spacing.scaleSmall) {
            Image(dsIcon: icon).font(.system(size: glyph, weight: .medium)).accessibilityHidden(true)
            Text(message)
                .equalTextStyle(EqualTokens.Text.scaleIosFootnoteRegular.with(weight: .medium))
                .lineLimit(2)
        }
        .foregroundStyle(EqualTokens.Color.componentToastContent)
        .padding(.horizontal, EqualTokens.Spacing.scaleComfortable)
        .padding(.vertical, EqualTokens.Spacing.optical14)
        .background(Capsule(style: .continuous).fill(style == .error ? EqualTokens.Color.componentToastError
                                                                      : EqualTokens.Color.componentToastBackground))
        .equalShadow(EqualTokens.Elevation.toast)
        .accessibilityElement(children: .combine)
    }
}

public struct EqualToastItem: Identifiable, Equatable {
    public let id = UUID()
    public var message: String
    public var style: EqualToast.Style
    public init(_ message: String, style: EqualToast.Style = .default(nil)) { self.message = message; self.style = style }
}

public extension View {
    /// Hosts a toast at the bottom of this view: 16 from the sides, 20 above the bottom, 2.5 s, fades over 0.3 s.
    /// Reduce Motion: it fades in place instead of rising. VoiceOver announces the message.
    func equalToast(_ item: Binding<EqualToastItem?>) -> some View { modifier(ToastHost(item: item)) }
}

private struct ToastHost: ViewModifier {
    @Binding var item: EqualToastItem?
    @Environment(\.accessibilityReduceMotion) private var reduceMotion

    func body(content: Content) -> some View {
        content.overlay(alignment: .bottom) {
            if let item {
                EqualToast(item.message, style: item.style)
                    .padding(.horizontal, EqualTokens.Spacing.scaleMedium)
                    .padding(.bottom, EqualTokens.Spacing.scaleComfortable)
                    .transition(reduceMotion ? .opacity : .move(edge: .bottom).combined(with: .opacity))
                    .task(id: item.id) {
                        AccessibilityNotification.Announcement(item.message).post()
                        try? await Task.sleep(for: .seconds(2.5)) // DS: no token (toast stays 2.5 s)
                        self.item = nil
                    }
            }
        }
        .animation(.easeInOut(duration: EqualTokens.Motion.durationModerate), value: item)
    }
}

// MARK: - State (D23)

// DS component: State
/// State (DS 2.6.0, D23): the one look for empty, error, no-internet and permission states, in both apps.
/// Kind × Size. Full: art at size.layout.state-art (160), block-gap 24, title (sheetTitle, text.primary), title-gap 8,
/// body (description, text.secondary), block-gap 24, a Primary Regular that fits its label. Inline: the kind's icon,
/// 24 in text.secondary, in a 64 tile (size.illustration.small) on bg.fill with radius.layout.card. Centred, text at
/// most size.layout.state-text-width (320). The action is never red and never pinned. New screens use this, not
/// EmptyStateView / ErrorView / ErrorScreen, which record what the apps ship today.
public struct EqualStateView: View {
    public enum Kind: String, CaseIterable, Sendable { case empty, error, noInternet, permission }
    public enum Size: String, CaseIterable, Sendable { case full, inline }

    let kind: Kind
    var size: Size
    var art: Image?
    let title: String
    let message: String
    var actionTitle: String?
    var action: (() -> Void)?

    public init(_ kind: Kind, size: Size = .full, art: Image? = nil, title: String, message: String,
                actionTitle: String? = nil, action: (() -> Void)? = nil) {
        self.kind = kind; self.size = size; self.art = art; self.title = title; self.message = message
        self.actionTitle = actionTitle; self.action = action
    }

    private var icon: DSIcon {
        switch kind {
        case .empty: return .chat
        case .error: return .errorCircle
        case .noInternet: return .offline
        case .permission: return .lock
        }
    }

    public var body: some View {
        VStack(spacing: 0) {
            Group {
                if size == .full, let art {
                    art.resizable().scaledToFit()
                        .frame(width: EqualTokens.Size.layoutStateArt, height: EqualTokens.Size.layoutStateArt)
                } else {
                    Image(dsIcon: icon).font(.system(size: EqualTokens.Size.iconLarge))
                        .foregroundStyle(EqualTokens.Color.textSecondary)
                        .frame(width: EqualTokens.Size.illustrationSmall, height: EqualTokens.Size.illustrationSmall)
                        .background(EqualTokens.Color.bgFill, in: RoundedRectangle(cornerRadius: EqualTokens.Radius.layoutCard, style: .continuous))
                }
            }
            .accessibilityHidden(true)
            .padding(.bottom, EqualTokens.Spacing.layoutBlockGap)
            VStack(spacing: EqualTokens.Spacing.layoutTitleGap) {
                Text(title)
                    .equalTextStyle(EqualTokens.Text.roleSheetTitle)
                    .foregroundStyle(EqualTokens.Color.textPrimary)
                    .accessibilityAddTraits(.isHeader)
                Text(message)
                    .equalTextStyle(EqualTokens.Text.roleDescription)
                    .foregroundStyle(EqualTokens.Color.textSecondary)
            }
            .frame(maxWidth: EqualTokens.Size.layoutStateTextWidth)
            if let actionTitle, let action {
                EqualButton(actionTitle, variant: .primary, size: .regular, action: action)
                    .padding(.top, EqualTokens.Spacing.layoutBlockGap)
            }
        }
        .multilineTextAlignment(.center)
        .padding(.horizontal, EqualTokens.Spacing.layoutScreenMargin)
        .padding(.vertical, size == .full ? EqualTokens.Spacing.layoutSectionSpacing : EqualTokens.Spacing.layoutCardPadding)
        .frame(maxWidth: .infinity)
    }
}

// MARK: - Empty state


// DS component: Empty state · Old UI
/// Retired by D23 for new screens (use EqualStateView); records what the app ships today.
/// Empty state · Old UI EmptyStateView (wraps ContentUnavailableView). Art at its image size, 10 above the title;
/// title Title 3 SemiBold in text.primary; description Subhead 15 in text.secondary, centred; optional CTA: a full-width
/// Regular (48) primary button 8 below. Text and action sit 32 (spacing.scale.xl) from the screen edges. SF-symbol art
/// is text.secondary, solid (D21: never fade text or glyphs by hand).
public struct EmptyStateView: View {
    public enum Art {
        /// A 3D illustration from assets/illustrations at its own size (Chats 194, Addresses 306, …).
        case illustration(Image, size: CGFloat)
        /// An SF symbol (No results: magnifyingglass 60; Content not found: 80).
        case symbol(DSIcon, size: CGFloat)
        case none
    }

    var art: Art
    let title: String
    var message: String?
    var ctaTitle: String?
    var action: (() -> Void)?

    public init(art: Art = .none, title: String, message: String? = nil, ctaTitle: String? = nil, action: (() -> Void)? = nil) {
        self.art = art; self.title = title; self.message = message; self.ctaTitle = ctaTitle; self.action = action
    }

    /// No results (magnifyingglass 60).
    public static func noResults(_ query: String) -> EmptyStateView {
        EmptyStateView(art: .symbol(.search, size: 60), // DS: no token (60)
                       title: EqualKitStrings.noResultsTitle, message: EqualKitStrings.noResultsMessage(query))
    }

    public var body: some View {
        VStack(spacing: 0) {
            switch art {
            case .illustration(let image, let size):
                image.resizable().scaledToFit().frame(width: size, height: size)
                    .padding(.bottom, EqualTokens.Spacing.optical10).accessibilityHidden(true)
            case .symbol(let icon, let size):
                Image(dsIcon: icon).font(.system(size: size))
                    .foregroundStyle(EqualTokens.Color.textSecondary)
                    .padding(.bottom, EqualTokens.Spacing.optical10).accessibilityHidden(true)
            case .none:
                EmptyView()
            }
            Text(title)
                .equalTextStyle(EqualTokens.Text.scaleIosTitle3Emphasized)
                .foregroundStyle(EqualTokens.Color.textPrimary)
                .accessibilityAddTraits(.isHeader)
            if let message {
                Text(message)
                    .equalTextStyle(EqualTokens.Text.scaleIosSubheadRegular)
                    .foregroundStyle(EqualTokens.Color.textSecondary)
                    .padding(.top, EqualTokens.Spacing.scaleSmall)
            }
            if let ctaTitle, let action {
                EqualButton(ctaTitle, variant: .primary, size: .regular, fullWidth: true, action: action)
                    .padding(.top, EqualTokens.Spacing.scaleSmall)
            }
        }
        .multilineTextAlignment(.center)
        .padding(.horizontal, EqualTokens.Spacing.scaleXl) // text and action 32 from the screen edges
    }
}

// MARK: - Error view

// DS component: Error view · Old UI
/// Retired by D23 for new screens (use EqualStateView); records what the app ships today.
/// Error view · Old UI ErrorView.
/// - Legacy: SF exclamationmark.triangle 60 in text.secondary, title, message in text.secondary, and a full-width
///   Retry capsule (arrow.clockwise + Callout SemiBold, padding 12): fill.danger-subtle with a feedback.error 1 edge,
///   label and icon (D21: status colours are feedback.*; sheet-action.* stays inside Sheet action). The app ships
///   system red here. Flagged to move to the Error screen pattern.
/// - Prominent: art (IconErrorExclamation 180), title, message in the Body role, then 28 below it a full-width Regular
///   (48) primary button 16 from the screen edges, then the underlined "Email support" (Callout SemiBold with a 16 mail
///   glyph before it, padding 20). Pass `pattern` (BackgroundErrorPattern): the art then sits centred in a full-width
///   band 442 high with the pattern behind it at 40% (opacity.disabled), 20 above the title.
/// - Every kind's block sits 32 (spacing.scale.xl) from the screen edges.
/// - Search: SF triangle 30 light, Body message, a Small primary "Retry" at hug width; 32 sides, 60 top.
/// - Consent denied: art 220 (AiConsentShield), Title 1 Bold, Callout in text.secondary, "Allow access" (24 sides, 32 above),
///   underlined "Need help?" 20 below.
public struct ErrorView: View {
    public enum Kind {
        case legacy(title: String = EqualKitStrings.couldntLoadThis, message: String)
        case prominent(art: Image?, title: String, message: String, actionTitle: String)
        case search(message: String)
        case consentDenied(art: Image?, title: String, message: String)
    }

    var kind: Kind
    var onRetry: () -> Void
    var onHelp: (() -> Void)?
    var actionTitle: String?
    var helpTitle: String?
    var pattern: Image?

    @ScaledMetric(relativeTo: .callout) private var linkGlyph = EqualTokens.Size.iconSmall

    /// actionTitle: the retry / allow button (default "Retry", or "Allow access" for consent denied). helpTitle: the
    /// underlined link (default "Email support", or "Need help?" for consent denied). Keys in EqualKitStrings.
    /// pattern: Prominent only, the BackgroundErrorPattern image drawn at 40% in a 442 band behind the art.
    public init(_ kind: Kind, actionTitle: String? = nil, helpTitle: String? = nil, pattern: Image? = nil,
                onRetry: @escaping () -> Void, onHelp: (() -> Void)? = nil) {
        self.kind = kind; self.actionTitle = actionTitle; self.helpTitle = helpTitle; self.pattern = pattern
        self.onRetry = onRetry; self.onHelp = onHelp
    }

    public var body: some View {
        switch kind {
        case .legacy(let title, let message): legacy(title: title, message: message)
        case .prominent(let art, let title, let message, let actionTitle):
            prominent(art: art, title: title, message: message, actionTitle: actionTitle)
        case .search(let message): search(message: message)
        case .consentDenied(let art, let title, let message): consent(art: art, title: title, message: message)
        }
    }

    private func legacy(title: String, message: String) -> some View {
        VStack(spacing: EqualTokens.Spacing.scaleMedium) {
            Image(dsIcon: .warning).font(.system(size: 60)) // DS: no token (60)
                .foregroundStyle(EqualTokens.Color.textSecondary)
                .accessibilityHidden(true)
            VStack(spacing: EqualTokens.Spacing.scaleSmall) {
                Text(title).equalTextStyle(EqualTokens.Text.scaleIosTitle3Emphasized)
                    .foregroundStyle(EqualTokens.Color.textPrimary).accessibilityAddTraits(.isHeader)
                Text(message).equalTextStyle(EqualTokens.Text.scaleIosSubheadRegular)
                    .foregroundStyle(EqualTokens.Color.textSecondary)
            }
            Button(action: onRetry) {
                Label { Text(actionTitle ?? EqualKitStrings.retry) } icon: { Image(dsIcon: .refresh) }
                    .equalTextStyle(EqualTokens.Text.scaleIosCalloutEmphasized)
                    .foregroundStyle(EqualTokens.Color.feedbackError)
                    .padding(EqualTokens.Spacing.scaleCompact)
                    .frame(maxWidth: .infinity, minHeight: EqualTokens.Size.controlMinTapTarget)
                    .background(Capsule().fill(EqualTokens.Color.fillDangerSubtle)) // equal-ds-ignore: the shipped legacy look (Error view · Legacy); new screens use Primary Regular (D22)
                    .overlay(Capsule().strokeBorder(EqualTokens.Color.feedbackError, lineWidth: EqualTokens.Stroke.border))
                    .contentShape(Capsule())
            }
            .buttonStyle(PressFade())
        }
        .multilineTextAlignment(.center)
        .padding(.horizontal, EqualTokens.Spacing.scaleXl) // the block is 32 from the sides
    }

    private func prominent(art: Image?, title: String, message: String, actionTitle: String) -> some View {
        VStack(spacing: 0) {
            if let pattern {
                // The art centred in a full-width band 442 high, the pattern behind it at 40%; 20 above the title.
                ZStack {
                    Color.clear.overlay(alignment: .top) { pattern.resizable().scaledToFill() }
                        .opacity(EqualTokens.Opacity.disabled)
                    if let art {
                        art.resizable().scaledToFit().frame(width: 180, height: 180) // DS: no token (180)
                    }
                }
                .frame(maxWidth: .infinity)
                .frame(height: 442) // DS: no token (the pattern band, 442 of the 552 art)
                .clipped()
                .accessibilityHidden(true)
                .padding(.bottom, EqualTokens.Spacing.scaleComfortable)
            } else if let art {
                art.resizable().scaledToFit().frame(width: 180, height: 180).accessibilityHidden(true) // DS: no token (180)
                    .padding(.bottom, EqualTokens.Spacing.scaleXl)
            }
            VStack(spacing: EqualTokens.Spacing.scaleSmall) {
                Text(title).equalTextStyle(EqualTokens.Text.scaleIosTitle2Emphasized)
                    .foregroundStyle(EqualTokens.Color.textPrimary).accessibilityAddTraits(.isHeader)
                Text(message).equalTextStyle(EqualTokens.Text.roleBody)
                    .foregroundStyle(EqualTokens.Color.textSecondary)
            }
            .padding(.horizontal, EqualTokens.Spacing.scaleXl) // the block is 32 from the sides
            EqualButton(actionTitle, variant: .primary, size: .regular, fullWidth: true, action: onRetry)
                .padding(.horizontal, EqualTokens.Spacing.layoutScreenMargin) // the action is 16 from the screen edges
                .padding(.top, EqualTokens.Spacing.optical28)
            if let onHelp {
                Button(action: onHelp) {
                    HStack(spacing: EqualTokens.Spacing.scaleSmall) {
                        Image(dsIcon: .mail).resizable().scaledToFit().frame(width: linkGlyph, height: linkGlyph)
                            .accessibilityHidden(true)
                        Text(helpTitle ?? EqualKitStrings.emailSupport)
                            .equalTextStyle(EqualTokens.Text.scaleIosCalloutEmphasized)
                            .underline()
                    }
                    .foregroundStyle(EqualTokens.Color.textPrimary)
                    .padding(EqualTokens.Spacing.scaleComfortable)
                    .contentShape(Rectangle())
                }
                .buttonStyle(PressFade())
            }
        }
        .multilineTextAlignment(.center)
    }

    private func search(message: String) -> some View {
        VStack(spacing: EqualTokens.Spacing.scaleMedium) {
            Image(dsIcon: .warning).font(.system(size: 30, weight: .light)) // DS: no token (30 light)
                // Ships raw #858484 / #B8B8B8; text.secondary is the nearest token.
                .foregroundStyle(EqualTokens.Color.textSecondary)
                .accessibilityHidden(true)
            Text(message).equalTextStyle(EqualTokens.Text.scaleIosBodyRegular)
                .foregroundStyle(EqualTokens.Color.textPrimary)
            EqualButton(actionTitle ?? EqualKitStrings.retry, variant: .primary, size: .small, action: onRetry)
        }
        .multilineTextAlignment(.center)
        .padding(.horizontal, EqualTokens.Spacing.scaleXl)
        .padding(.top, 60) // DS: no token (60 top)
    }

    private func consent(art: Image?, title: String, message: String) -> some View {
        VStack(spacing: 0) {
            if let art {
                art.resizable().scaledToFit().frame(width: 220, height: 220).accessibilityHidden(true) // DS: no token (220)
            }
            Text(title).equalTextStyle(EqualTokens.Text.scaleIosTitle1Emphasized)
                .foregroundStyle(EqualTokens.Color.textPrimary).accessibilityAddTraits(.isHeader)
                .padding(.top, EqualTokens.Spacing.scaleLarge)
            Text(message).equalTextStyle(EqualTokens.Text.scaleIosCalloutRegular)
                .foregroundStyle(EqualTokens.Color.textSecondary)
                .padding(.top, EqualTokens.Spacing.scaleSmall)
            EqualButton(actionTitle ?? EqualKitStrings.allowAccess, variant: .primary, fullWidth: true, action: onRetry)
                .padding(.horizontal, EqualTokens.Spacing.scaleLarge)
                .padding(.top, EqualTokens.Spacing.scaleXl)
            if let onHelp {
                Button(helpTitle ?? EqualKitStrings.needHelp, action: onHelp)
                    .equalTextStyle(EqualTokens.Text.scaleIosCalloutEmphasized).underline()
                    .foregroundStyle(EqualTokens.Color.textPrimary)
                    .frame(minHeight: EqualTokens.Size.controlMinTapTarget)
                    .padding(.top, EqualTokens.Spacing.scaleComfortable)
            }
        }
        .multilineTextAlignment(.center)
        .padding(.horizontal, EqualTokens.Spacing.layoutScreenMargin)
    }
}

// MARK: - Error screen

// DS component: Error screen · Old UI
/// Error screen · Old UI ErrorStateScreen — the full-screen error on Chats and Timeline first load. 3D art 192
/// (ErrorStateNoInternet when offline, else ErrorStateGeneric; capped at 120 at accessibility sizes), 10 to the text;
/// title Title 2 SemiBold, message Body 17 in text.secondary, 8 apart, 32 from the sides; a full-width Regular (48)
/// primary "Try again" in a 16-padded area; a lime 28% glow (272 circle, Figma layer blur 150 = a blur radius of 75)
/// rising from the bottom. VoiceOver announces the title.
public struct ErrorScreen: View {
    public enum Kind: Sendable { case somethingWentWrong, noInternet }

    var kind: Kind
    var art: Image?
    var customTitle: String?
    var customMessage: String?
    var retryTitle: String
    let onRetry: () -> Void

    @Environment(\.dynamicTypeSize) private var dynamicTypeSize

    /// title / message override the defaults; name what failed ("Couldn't load this chat").
    public init(_ kind: Kind, title: String? = nil, message: String? = nil, retryTitle: String = EqualKitStrings.tryAgain,
                art: Image? = nil, onRetry: @escaping () -> Void) {
        self.kind = kind; self.customTitle = title; self.customMessage = message; self.retryTitle = retryTitle
        self.art = art; self.onRetry = onRetry
    }

    // Copy shared by all three kits (Playbook patterns.error: name what failed, then the way forward; copy_lint clean).
    private var title: String {
        customTitle ?? (kind == .noInternet ? EqualKitStrings.offlineTitle : EqualKitStrings.errorScreenTitle)
    }
    private var message: String {
        customMessage ?? (kind == .noInternet ? EqualKitStrings.offlineMessage : EqualKitStrings.errorScreenMessage)
    }

    public var body: some View {
        ZStack(alignment: .bottom) {
            EqualTokens.Color.bgPrimary.ignoresSafeArea()
            Circle()
                .fill(EqualTokens.Color.brandLime.opacity(0.28)) // DS: no token (glow 28%)
                .frame(width: 272, height: 272) // DS: no token (glow 272)
                .blur(radius: 75) // DS: no token (Figma layer blur 150 = a blur radius of 75)
                .offset(y: 136) // DS: no token (half the glow, rising from the bottom)
                .accessibilityHidden(true)
            VStack(spacing: 0) {
                Spacer()
                Group {
                    if let art {
                        art.resizable().scaledToFit()
                    } else {
                        Image(dsIcon: kind == .noInternet ? .offline : .warning).resizable().scaledToFit()
                            .foregroundStyle(EqualTokens.Color.textSecondary)
                    }
                }
                .frame(width: artSize, height: artSize)
                .accessibilityHidden(true)
                .padding(.bottom, EqualTokens.Spacing.optical10)
                VStack(spacing: EqualTokens.Spacing.scaleSmall) {
                    Text(title)
                        .equalTextStyle(EqualTokens.Text.scaleIosTitle2Emphasized.with(weight: .semibold))
                        .foregroundStyle(EqualTokens.Color.textPrimary)
                        .accessibilityAddTraits(.isHeader)
                    Text(message)
                        .equalTextStyle(EqualTokens.Text.scaleIosBodyRegular)
                        .foregroundStyle(EqualTokens.Color.textSecondary)
                }
                .multilineTextAlignment(.center)
                .padding(.horizontal, EqualTokens.Spacing.scaleXl) // title and message 32 from the sides
                Spacer()
                EqualButton(retryTitle, variant: .primary, size: .regular, fullWidth: true, action: onRetry)
                    .padding(EqualTokens.Spacing.scaleMedium)
            }
        }
        .onAppear { AccessibilityNotification.Announcement(title).post() }
    }

    private var artSize: CGFloat {
        dynamicTypeSize.isAccessibilitySize ? EqualTokens.Size.illustrationLarge : 192 // DS: no token (art 192)
    }
}

// MARK: - Spinner

// DS component: Spinner
/// Spinner · Messages EqualSpinner: an arc (trim 0.72) with a 2 round stroke, one turn per second, drawn at 18 inside
/// the 20 frame. It replaces a button's label while loading. Equal AI uses the system ProgressView instead.
/// Reduce Motion: the arc stays still and breathes in opacity instead of turning.
public struct EqualSpinner: View {
    var color: Color
    var accessibilityLabelText: String
    @State private var spinning = false
    @Environment(\.accessibilityReduceMotion) private var reduceMotion

    public init(color: Color = EqualTokens.Color.textPrimary, accessibilityLabel: String = EqualKitStrings.loading) {
        self.color = color; self.accessibilityLabelText = accessibilityLabel
    }

    public var body: some View {
        Circle()
            .trim(from: 0, to: 0.72) // DS: no token (arc 0.72)
            .stroke(color, style: StrokeStyle(lineWidth: EqualTokens.Stroke.thick, lineCap: .round))
            .frame(width: 18, height: 18) // DS: no token (arc drawn at 18)
            .rotationEffect(.degrees(reduceMotion ? 0 : (spinning ? 360 : 0)))
            .opacity(reduceMotion && spinning ? EqualTokens.Opacity.muted : EqualTokens.Opacity.full)
            .frame(width: EqualTokens.Size.iconMedium, height: EqualTokens.Size.iconMedium)
            .onAppear {
                withAnimation(reduceMotion
                              ? .easeInOut(duration: EqualTokens.Motion.durationLoop).repeatForever(autoreverses: true)
                              : .linear(duration: 1).repeatForever(autoreverses: false)) { // DS: no token (1 turn/s)
                    spinning = true
                }
            }
            .accessibilityLabel(accessibilityLabelText)
    }
}

// MARK: - Skeleton

// DS component: Skeleton
/// Skeleton, in component.skeleton.fill in both brands (D21). Messages (EqualSkeleton): Bar (capsule), Circle and Block
/// (radius 8) that pulse to 60%. Equal AI: capsule bars and radius-16 blocks with a white shimmer band (85% light, 14% dark),
/// 0.7 of the width, sweeping every 1.3 s. Reduce Motion: static shapes. Skeleton shapes are hidden from VoiceOver;
/// label the loading container instead (`.accessibilityLabel("Loading")`).
public struct EqualSkeleton: View {
    public enum Shape: Sendable { case bar(width: CGFloat?, height: CGFloat), circle(CGFloat), block(width: CGFloat?, height: CGFloat) }
    public enum Motion: Sendable { case pulse, shimmer }

    var shape: Shape
    var motion: Motion

    @State private var phase = false
    @Environment(\.accessibilityReduceMotion) private var reduceMotion
    @Environment(\.colorScheme) private var colorScheme

    /// Motion follows the brand: Equal AI shimmers, Messages pulses.
    public init(_ shape: Shape, motion: Motion? = nil) {
        self.shape = shape
        self.motion = motion ?? (EqualKitBrand.current == .equalAI ? .shimmer : .pulse)
    }

    private var fill: Color { EqualTokens.Color.componentSkeletonFill } // one skeleton token, whatever the motion or brand

    private var clip: AnyShape {
        switch shape {
        case .bar: return AnyShape(Capsule())
        case .circle: return AnyShape(Circle())
        case .block:
            return AnyShape(RoundedRectangle(cornerRadius: motion == .shimmer ? EqualTokens.Radius.scaleM : EqualTokens.Radius.scaleS,
                                             style: .continuous))
        }
    }

    private var size: (CGFloat?, CGFloat) {
        switch shape {
        case .bar(let w, let h), .block(let w, let h): return (w, h)
        case .circle(let d): return (d, d)
        }
    }

    public var body: some View {
        let (w, h) = size
        clip.fill(fill)
            .frame(width: w, height: h)
            .frame(maxWidth: w == nil ? .infinity : nil)
            .overlay {
                if motion == .shimmer && !reduceMotion {
                    GeometryReader { geo in
                        let band = geo.size.width * 0.7 // DS: no token (band 0.7 of the width)
                        LinearGradient(colors: [.clear,
                                                EqualTokens.Color.brandWhite.opacity(colorScheme == .dark ? 0.14 : 0.85), // DS: no token (shimmer 85% / 14%)
                                                .clear], startPoint: .leading, endPoint: .trailing)
                            .frame(width: band)
                            .offset(x: phase ? geo.size.width : -band)
                    }
                    .clipShape(clip)
                }
            }
            .opacity(motion == .pulse && phase && !reduceMotion ? EqualTokens.Opacity.muted : EqualTokens.Opacity.full)
            .onAppear {
                guard !reduceMotion else { return }
                let animation: Animation = motion == .shimmer
                    ? .linear(duration: 1.3).repeatForever(autoreverses: false) // DS: no token (sweep every 1.3 s)
                    : .easeInOut(duration: EqualTokens.Motion.durationLoop).repeatForever(autoreverses: true)
                withAnimation(animation) { phase = true }
            }
            .accessibilityHidden(true)
    }
}

// DS component: Skeleton row
/// Skeleton row (Messages): a 60 circle (size.avatar.chat-list) and two pills (140 × 12, full × 10), 12 apart, padding
/// 16 × 12, so the row is 84 high.
public struct EqualSkeletonRow: View {
    var showsAvatar: Bool
    public init(showsAvatar: Bool = true) { self.showsAvatar = showsAvatar }
    public var body: some View {
        HStack(spacing: EqualTokens.Spacing.scaleCompact) {
            if showsAvatar { EqualSkeleton(.circle(EqualTokens.Size.avatarChatList)) }
            VStack(alignment: .leading, spacing: EqualTokens.Spacing.scaleCompact) {
                EqualSkeleton(.bar(width: 140, height: EqualTokens.Spacing.scaleCompact)) // DS: no token (140)
                EqualSkeleton(.bar(width: nil, height: 10)) // DS: no token (10)
            }
        }
        .padding(.horizontal, EqualTokens.Spacing.scaleMedium)
        .padding(.vertical, EqualTokens.Spacing.scaleCompact)
    }
}

// MARK: - Progress bar

// DS component: Progress bar
/// Progress bar · Equal AI MultiStepProgressBar (6 onboarding screens). One 4-tall capsule per step, 4 apart, padding
/// 16 × 8; track fill.medium; done steps full and the active step filled to its percentage in button.primary
/// (animates 0.3 s). Options: Finish later (Caption Medium in text.secondary) and a trailing action (a small system
/// .bordered button tinted text.action, not a DS kind, flagged for adoption).
public struct MultiStepProgressBar: View {
    let steps: Int
    let current: Int
    var progress: Double
    var onFinishLater: (() -> Void)?
    var trailingAction: (title: String, action: () -> Void)?
    var finishLaterTitle: String

    @Environment(\.accessibilityReduceMotion) private var reduceMotion

    /// `current` is 1-based; `progress` (0…1) fills the active step.
    public init(steps: Int, current: Int, progress: Double = 1, onFinishLater: (() -> Void)? = nil,
                trailingAction: (title: String, action: () -> Void)? = nil,
                finishLaterTitle: String = EqualKitStrings.finishLater) {
        self.finishLaterTitle = finishLaterTitle
        self.steps = steps; self.current = current; self.progress = progress
        self.onFinishLater = onFinishLater; self.trailingAction = trailingAction
    }

    private func fraction(_ index: Int) -> Double {
        if index < current { return 1 }
        if index == current { return min(max(progress, 0), 1) }
        return 0
    }

    public var body: some View {
        HStack(spacing: EqualTokens.Spacing.scaleCompact) {
            HStack(spacing: EqualTokens.Spacing.scaleXs) {
                ForEach(1...max(steps, 1), id: \.self) { index in
                    GeometryReader { geo in
                        ZStack(alignment: .leading) {
                            Capsule().fill(EqualTokens.Color.fillMedium) // the unfilled track (D21)
                            Capsule().fill(EqualTokens.Color.buttonPrimary)
                                .frame(width: geo.size.width * fraction(index))
                        }
                    }
                    .frame(height: EqualTokens.Spacing.scaleXs)
                }
            }
            .animation(reduceMotion ? nil : .easeInOut(duration: EqualTokens.Motion.durationModerate), value: progress)
            .animation(reduceMotion ? nil : .easeInOut(duration: EqualTokens.Motion.durationModerate), value: current)
            .accessibilityElement()
            .accessibilityLabel(EqualKitStrings.stepOf(current, steps))
            .accessibilityValue(EqualKitStrings.percent(Int(progress * 100)))

            if let onFinishLater {
                Button(finishLaterTitle, action: onFinishLater)
                    .equalTextStyle(EqualTokens.Text.scaleIosCaption1Medium)
                    .foregroundStyle(EqualTokens.Color.textSecondary)
                    .frame(minHeight: EqualTokens.Size.controlMinTapTarget)
            }
            if let trailingAction {
                // an action on a row: Tonal, Small (D22)
                EqualButton(trailingAction.title, variant: .tonal, size: .small, action: trailingAction.action)
            }
        }
        .padding(.horizontal, EqualTokens.Spacing.scaleMedium)
        .padding(.vertical, EqualTokens.Spacing.scaleSmall)
    }
}

// MARK: - Previews

#Preview("Toast · styles") {
    VStack(spacing: EqualTokens.Spacing.scaleMedium) {
        EqualToast("Marked as read", style: .default(.messageCheck))
        EqualToast("Chat deleted")
        EqualToast("Saved", style: .success)
        EqualToast("Couldn't mute. Try again.", style: .error)
    }
    .padding(EqualTokens.Spacing.layoutScreenMargin)
    .frame(maxWidth: .infinity, maxHeight: .infinity)
    .background(EqualTokens.Color.bgPrimary)
}

#Preview("Toast · host · dark") {
    struct Demo: View {
        @State var toast: EqualToastItem? = EqualToastItem("Saved", style: .success)
        var body: some View {
            EqualTokens.Color.bgPrimary.ignoresSafeArea()
                .overlay { EqualButton("Show toast", variant: .primary) { toast = EqualToastItem("Saved", style: .success) } }
                .equalToast($toast)
        }
    }
    return Demo().preferredColorScheme(.dark)
}

#Preview("Empty state") {
    VStack(spacing: EqualTokens.Spacing.scaleXxl) {
        EmptyStateView.noResults("Ravi")
        EmptyStateView(title: "No muted contacts", message: "People you mute show up here.")
        EmptyStateView(art: .symbol(.chat, size: EqualTokens.Size.illustrationSmall), title: "No chats yet",
                       message: "Calls Equal handles show up here.", ctaTitle: "Set up call forwarding") {}
    }
    .frame(maxWidth: .infinity, maxHeight: .infinity)
    .background(EqualTokens.Color.bgPrimary)
}

#Preview("Error view · legacy") {
    ErrorView(.legacy(message: "Your instructions didn't load."), onRetry: {})
        .frame(maxHeight: .infinity).background(EqualTokens.Color.bgPrimary)
}

#Preview("Error view · prominent") {
    ErrorView(.prominent(art: nil, title: "We couldn't delete your account",
                         message: "Try again, or write to us and we'll do it for you.", actionTitle: "Try again"),
              onRetry: {}, onHelp: {})
        .frame(maxHeight: .infinity).background(EqualTokens.Color.bgPrimary)
}

#Preview("Error view · search") {
    ErrorView(.search(message: "Search isn't working right now."), onRetry: {})
        .frame(maxHeight: .infinity, alignment: .top).background(EqualTokens.Color.bgPrimary)
}

#Preview("Error view · consent denied · dark") {
    ErrorView(.consentDenied(art: nil, title: "Equal needs your consent",
                             message: "Allow access so Equal can learn how you like calls handled."),
              onRetry: {}, onHelp: {})
        .frame(maxHeight: .infinity).background(EqualTokens.Color.bgPrimary).preferredColorScheme(.dark)
}

#Preview("Error screen · something went wrong") { ErrorScreen(.somethingWentWrong) {} }
#Preview("Error screen · no internet · dark") { ErrorScreen(.noInternet) {}.preferredColorScheme(.dark) }

#Preview("Spinner & skeleton") {
    VStack(alignment: .leading, spacing: EqualTokens.Spacing.scaleLarge) {
        HStack { EqualSpinner(); EqualSpinner(color: EqualTokens.Color.textAction) }
        EqualSkeleton(.bar(width: 180, height: EqualTokens.Spacing.scaleCompact), motion: .shimmer)
        EqualSkeleton(.block(width: nil, height: EqualTokens.Size.illustrationSmall), motion: .shimmer)
        EqualSkeleton(.bar(width: 180, height: EqualTokens.Spacing.scaleCompact), motion: .pulse)
        EqualSkeleton(.circle(EqualTokens.Size.avatarMedium), motion: .pulse)
        EqualSkeleton(.block(width: nil, height: EqualTokens.Size.illustrationSmall), motion: .pulse)
        EqualSkeletonRow()
    }
    .padding(EqualTokens.Spacing.layoutScreenMargin)
    .background(EqualTokens.Color.bgPrimary)
    .accessibilityLabel("Loading")
}

#Preview("Spinner & skeleton · dark") {
    VStack { EqualSpinner(); EqualSkeletonRow() }
        .padding().background(EqualTokens.Color.bgPrimary).preferredColorScheme(.dark)
}

#Preview("Progress bar · steps") {
    VStack(spacing: EqualTokens.Spacing.scaleLarge) {
        MultiStepProgressBar(steps: 3, current: 1, progress: 0.4)
        MultiStepProgressBar(steps: 3, current: 2, progress: 0.7, onFinishLater: {})
        MultiStepProgressBar(steps: 3, current: 3, progress: 1, trailingAction: ("Tutorial", {}))
    }
    .background(EqualTokens.Color.bgPrimary)
}

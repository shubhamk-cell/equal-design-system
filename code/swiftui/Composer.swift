//  Equal design system · component code for SwiftUI. This file lives in the design system repository at
//  code/swiftui/Composer.swift. Change it there: every other copy (the equal-ds plugin keeps one) is synced from it.
//  Starter code built on the generated tokens: every `EqualTokens.*` name is in dist/ios/<Style>/EqualTokens.swift.
//  code/README.md says what else it needs. A `// DS component:` line names the component a view is the code for;
//  scripts/code_index.py reads those lines into code/index.json.
//
//  Composer.swift · equal-ds SwiftUI reference kit
//
//  Assistant composer · Equal AI (AssistantComposer + SendVoiceNoteBar): one bar, two modes, every control 52 high,
//  12 apart. Voice first: keyboard disc + "Send voice note" pill. Text: raised field + gradient orb.
//  Values are `EqualTokens.*`; literals carry `// DS: no token`.

import SwiftUI

// MARK: - Feature art (no tokens)

// DS helper: the voice gradient of Assistant composer
/// The voice gradient of the Assistant composer (Figma 31:162). The DS calls it raw feature art: there is no gradient
/// token, so the stops are written here.
public struct AssistantVoiceGradient: View {
    @Environment(\.colorScheme) private var colorScheme
    public init() {}

    // D3 CONFLICT: the original brief's fixed rule says "Speak to Equal", #8CEA35 → #00B140 with an inset white 35%
    // top highlight and a white label; the DS (Assistant composer 31:162) says the values used here. Design decides
    // (RECONCILIATION D3); this follows the DS.
    static let lightStops: [Gradient.Stop] = [
        .init(color: Color(composerHex: 0xA3EA56), location: 0), // DS: no token (feature art)
        .init(color: Color(composerHex: 0x8BD954), location: 0.288), // DS: no token (feature art)
        .init(color: Color(composerHex: 0x4FAE4F), location: 1), // DS: no token (feature art)
    ]
    static let darkStops: [Gradient.Stop] = [
        .init(color: Color(composerHex: 0x00B140), location: 0), // DS: no token (feature art)
        .init(color: Color(composerHex: 0x36C739), location: 0.288), // DS: no token (feature art; middle stop position as light)
        .init(color: Color(composerHex: 0xBAFF29), location: 1), // DS: no token (feature art)
    ]

    public var body: some View {
        LinearGradient(stops: colorScheme == .dark ? Self.darkStops : Self.lightStops,
                       startPoint: .top, endPoint: .bottom)
    }
}

/// Cancel red of the held / locked states: #D22F27 light, #FF6B5E dark (raw feature art).
struct ComposerCancelRed {
    static func color(_ scheme: ColorScheme) -> Color {
        scheme == .dark ? Color(composerHex: 0xFF6B5E) : Color(composerHex: 0xD22F27) // DS: no token (feature art)
    }
}

/// A raw feature-art colour (no token). Internal: the other kit files use it for their feature art too.
extension Color {
    init(composerHex hex: UInt32) {
        self.init(red: Double((hex >> 16) & 0xFF) / 255, green: Double((hex >> 8) & 0xFF) / 255, blue: Double(hex & 0xFF) / 255)
    }
}

// MARK: - Send voice note pill

// DS helper: the Send voice note pill of Assistant composer
/// The "Send voice note" pill: vertical voice gradient, full radius, drop shadow 0/2/8 black 8% (Elevation level1),
/// mic 20 + Role/button label in text.on-inverse (D3; D21: a label takes a text token). Used inside AssistantComposer;
/// exposed for other hosts.
/// Strings (EqualKitStrings, table "EqualKit"): title `equal.composer.voice.send` "Send voice note", sendingTitle
/// `equal.composer.voice.sending` "Sending…", accessibilityLabel defaults to the visible label
/// (`equal.composer.voice.sending.a11y` "Sending voice note" while sending).
public struct SendVoiceNotePill: View {
    var title: String
    var sendingTitle: String
    var accessibilityLabel: String?
    var isSending: Bool
    @ScaledMetric(relativeTo: .body) private var height: CGFloat = 52 // DS: no token (composer controls 52)
    @ScaledMetric(relativeTo: .body) private var glyph = EqualTokens.Size.iconMedium

    public init(title: String = EqualKitStrings.voiceSend, sendingTitle: String = EqualKitStrings.voiceSending,
                accessibilityLabel: String? = nil, isSending: Bool = false) {
        self.title = title; self.sendingTitle = sendingTitle; self.accessibilityLabel = accessibilityLabel; self.isSending = isSending
    }

    public var body: some View {
        HStack(spacing: EqualTokens.Spacing.scaleSmall) {
            if isSending {
                EqualSpinner(color: EqualTokens.Color.textOnInverse)
                Text(sendingTitle)
            } else {
                Image(dsIcon: .microphone).font(.system(size: glyph)).accessibilityHidden(true)
                Text(title)
            }
        }
        .equalTextStyle(EqualTokens.Text.roleButton)
        .foregroundStyle(EqualTokens.Color.textOnInverse)
        .frame(maxWidth: .infinity, minHeight: height)
        .background(AssistantVoiceGradient().clipShape(RoundedRectangle(cornerRadius: EqualTokens.Radius.scaleFull, style: .continuous)))
        .equalShadow(EqualTokens.Elevation.level1)
        .accessibilityElement(children: .ignore)
        .accessibilityLabel(accessibilityLabel ?? (isSending ? EqualKitStrings.voiceSendingAccessibility : title))
    }
}

// MARK: - Waveform

// DS helper: the live waveform of Assistant composer
/// Live waveform: bars 2.5 wide, 2 apart, up to 30 high.
struct VoiceWaveform: View {
    var levels: [CGFloat]
    var color: Color
    private let barWidth: CGFloat = 2.5 // DS: no token (bars 2.5 wide)
    private let maxHeight: CGFloat = 30 // DS: no token (up to 30 high)

    var body: some View {
        HStack(alignment: .center, spacing: EqualTokens.Spacing.scaleXxs) {
            ForEach(Array(levels.enumerated()), id: \.offset) { _, level in
                Capsule().fill(color)
                    .frame(width: barWidth, height: max(EqualTokens.Spacing.scaleXs, maxHeight * min(max(level, 0), 1)))
            }
        }
        .frame(height: maxHeight)
        .accessibilityHidden(true)
    }
}

// MARK: - Assistant composer

// DS component: Assistant composer
/// Assistant composer · Equal AI. Hosts open in text or voice; the mic and the keyboard disc switch between them on one
/// spring (the orb stretches into the pill, the field shrinks into the disc). Reduce Motion: a cross-fade.
///
/// Voice states: Idle (keyboard disc + pill), Sending (spinner + "Sending…"), Held (one full-width bg.raised pill with
/// an edge of text.action at 40% (opacity.disabled), a double chevron «, "Slide left to cancel" and a live waveform, no
/// timer; the caption 8 above is a small capsule: bg.raised, a 1 stroke.subtle edge, padding 6 × 12, helper text in
/// text.secondary), Held · cancel (a bin glyph and "Release to delete" in place of the chevron and hint; text, caption
/// and waveform turn red and the edge is the cancel red at 60%), Locked (delete disc · recording pill with timer and
/// waveform, the same text.action 40% edge · send disc on the gradient).
/// Text states: Empty (orb shows mic → switches to voice) and Typing (orb shows send).
///
/// VoiceOver can't hold a press: the pill offers a "Record voice note" action that goes straight to Locked, where
/// delete and send are buttons.
public struct AssistantComposer: View {
    public enum Mode: Sendable { case text, voice }
    public enum VoiceState: Sendable { case idle, sending, held, heldCancel, locked }

    @Binding var mode: Mode
    @Binding var text: String
    @Binding var voiceState: VoiceState
    var levels: [CGFloat]
    var elapsed: TimeInterval
    var strings: ComposerStrings
    var onSendText: (String) -> Void
    var onVoiceStart: () -> Void
    var onVoiceSend: () -> Void
    var onVoiceCancel: () -> Void

    @Environment(\.colorScheme) private var colorScheme
    @Environment(\.accessibilityReduceMotion) private var reduceMotion
    @Namespace private var morph
    @FocusState private var fieldFocused: Bool
    @ScaledMetric(relativeTo: .body) private var control: CGFloat = 52 // DS: no token (composer controls 52)
    @ScaledMetric(relativeTo: .body) private var glyph = EqualTokens.Size.iconMedium

    /// Slide-left distance that arms cancel; drag-up distance that locks.
    private let cancelDistance: CGFloat = 80 // DS: no token (kit choice; the spec gives no threshold)
    private let lockDistance: CGFloat = 60 // DS: no token (kit choice)

    public init(mode: Binding<Mode>, text: Binding<String>, voiceState: Binding<VoiceState>, levels: [CGFloat] = [],
                elapsed: TimeInterval = 0, strings: ComposerStrings = .standard,
                onSendText: @escaping (String) -> Void = { _ in }, onVoiceStart: @escaping () -> Void = {},
                onVoiceSend: @escaping () -> Void = {}, onVoiceCancel: @escaping () -> Void = {}) {
        self._mode = mode; self._text = text; self._voiceState = voiceState; self.levels = levels; self.elapsed = elapsed
        self.strings = strings; self.onSendText = onSendText; self.onVoiceStart = onVoiceStart
        self.onVoiceSend = onVoiceSend; self.onVoiceCancel = onVoiceCancel
    }

    private var cancelRed: Color { ComposerCancelRed.color(colorScheme) }
    private var switchAnimation: Animation {
        reduceMotion ? .easeInOut(duration: EqualTokens.Motion.durationFast)
                     : .spring(response: EqualTokens.Motion.springDefaultResponse)
    }

    public var body: some View {
        Group {
            switch mode {
            case .text: textBar
            case .voice: voiceBar
            }
        }
        .padding(.horizontal, EqualTokens.Spacing.scaleMedium)
        .padding(.vertical, EqualTokens.Spacing.scaleSmall)
        .animation(switchAnimation, value: mode)
        .animation(switchAnimation, value: voiceState)
    }

    // MARK: Voice

    @ViewBuilder private var voiceBar: some View {
        if voiceState == .locked {
            lockedBar
        } else {
            let held = voiceState == .held || voiceState == .heldCancel
            let cancelling = voiceState == .heldCancel
            VStack(spacing: EqualTokens.Spacing.scaleSmall) {
                if held {
                    Text(cancelling ? strings.releaseToCancel : strings.releaseToSend)
                        .equalTextStyle(EqualTokens.Text.roleHelper)
                        .foregroundStyle(cancelling ? cancelRed : EqualTokens.Color.textSecondary)
                        .multilineTextAlignment(.center)
                        .padding(.vertical, EqualTokens.Spacing.optical6)
                        .padding(.horizontal, EqualTokens.Spacing.scaleCompact)
                        .background(Capsule(style: .continuous).fill(EqualTokens.Color.bgRaised))
                        .overlay(Capsule(style: .continuous).strokeBorder(EqualTokens.Color.strokeSubtle, lineWidth: EqualTokens.Stroke.thin))
                        .accessibilityHidden(true)
                }
                HStack(spacing: EqualTokens.Spacing.scaleCompact) {
                    if !held {
                        Button { mode = .text; fieldFocused = true } label: {
                            Image(dsIcon: .keyboard)
                                .font(.system(size: glyph))
                                .foregroundStyle(EqualTokens.Color.textSecondary)
                                .frame(width: control, height: control)
                                .background(Circle().fill(EqualTokens.Color.bgRaised))
                                .overlay(Circle().strokeBorder(EqualTokens.Color.strokeMedium, lineWidth: EqualTokens.Stroke.thin))
                                .equalShadow(EqualTokens.Elevation.level1)
                                .modifier(Morph(id: "field", namespace: morph, enabled: !reduceMotion))
                        }
                        .buttonStyle(PressFade())
                        .accessibilityLabel(strings.typeMessage)
                        .transition(.opacity)
                    }
                    // One view for idle, sending and held, so the hold gesture survives the state change.
                    Group {
                        if held {
                            heldPill(cancelling: cancelling)
                        } else {
                            SendVoiceNotePill(title: strings.voiceSend, sendingTitle: strings.voiceSending,
                                              isSending: voiceState == .sending)
                        }
                    }
                    .modifier(Morph(id: "orb", namespace: morph, enabled: !reduceMotion))
                    .gesture(holdGesture)
                    .accessibilityElement(children: .combine)
                    .accessibilityLabel(held ? (cancelling ? strings.recordingReleaseCancel : strings.recordingReleaseSend)
                                             : (voiceState == .sending ? strings.voiceSendingAccessibility : strings.voiceSend))
                    .accessibilityAddTraits(.isButton)
                    .accessibilityHint(voiceState == .idle ? strings.voiceHint : "")
                    .accessibilityAction(named: Text(strings.voiceRecordAction)) {
                        guard voiceState == .idle else { return }
                        voiceState = .locked; onVoiceStart()
                    }
                }
            }
        }
    }

    private func heldPill(cancelling: Bool) -> some View {
        let ink = cancelling ? cancelRed : EqualTokens.Color.textSecondary
        return HStack(spacing: EqualTokens.Spacing.scaleSmall) {
            if cancelling {
                Image(dsIcon: .delete).font(.system(size: EqualTokens.Size.iconSmall)).accessibilityHidden(true)
            } else {
                // The double chevron «: SF Symbols has it as one glyph; DSIcon has no meaning for it.
                Image(systemName: "chevron.backward.2").font(.system(size: EqualTokens.Size.iconSmall)).accessibilityHidden(true)
            }
            Text(cancelling ? strings.releaseToCancel : strings.slideToCancel).equalTextStyle(EqualTokens.Text.roleHelper)
            Spacer(minLength: EqualTokens.Spacing.scaleSmall)
            VoiceWaveform(levels: levels, color: cancelling ? cancelRed : EqualTokens.Color.textAction)
        }
        .foregroundStyle(ink)
        .padding(.horizontal, EqualTokens.Spacing.scaleComfortable)
        .frame(maxWidth: .infinity, minHeight: control)
        .background(Capsule(style: .continuous).fill(EqualTokens.Color.bgRaised))
        // The recording pill's edge: text.action at 40% (opacity.disabled); the cancel red at 60% while cancelling.
        .overlay(Capsule(style: .continuous).strokeBorder(cancelling ? cancelRed.opacity(EqualTokens.Opacity.muted)
                                                                     : EqualTokens.Color.textAction.opacity(EqualTokens.Opacity.disabled),
                                                          lineWidth: EqualTokens.Stroke.thin))
    }

    private var lockedBar: some View {
        HStack(spacing: EqualTokens.Spacing.scaleCompact) {
            Button { voiceState = .idle; onVoiceCancel() } label: {
                Image(dsIcon: .delete)
                    .font(.system(size: glyph))
                    .foregroundStyle(cancelRed)
                    .frame(width: control, height: control)
                    .background(Circle().fill(EqualTokens.Color.bgRaised))
                    .overlay(Circle().strokeBorder(EqualTokens.Color.strokeMedium, lineWidth: EqualTokens.Stroke.thin))
                    .equalShadow(EqualTokens.Elevation.level1)
            }
            .buttonStyle(PressFade())
            .accessibilityLabel(strings.deleteRecording)

            HStack(spacing: EqualTokens.Spacing.scaleSmall) {
                Text(Self.format(elapsed))
                    .equalTextStyle(EqualTokens.Text.roleStatus)
                    .monospacedDigit()
                    .foregroundStyle(EqualTokens.Color.textPrimary)
                Spacer(minLength: EqualTokens.Spacing.scaleSmall)
                VoiceWaveform(levels: levels, color: EqualTokens.Color.textAction)
            }
            .padding(.horizontal, EqualTokens.Spacing.scaleComfortable)
            .frame(maxWidth: .infinity, minHeight: control)
            .background(Capsule(style: .continuous).fill(EqualTokens.Color.bgRaised))
            // The recording pill's edge: text.action at 40% (opacity.disabled).
            .overlay(Capsule(style: .continuous).strokeBorder(EqualTokens.Color.textAction.opacity(EqualTokens.Opacity.disabled),
                                                              lineWidth: EqualTokens.Stroke.thin))
            .accessibilityElement(children: .combine)
            .accessibilityLabel(strings.recordingElapsed(Self.format(elapsed)))

            Button { voiceState = .sending; onVoiceSend() } label: {
                Image(dsIcon: .arrowUp)
                    .font(.system(size: glyph, weight: .semibold))
                    .foregroundStyle(EqualTokens.Color.textOnInverse)
                    .frame(width: control, height: control)
                    .background(AssistantVoiceGradient().clipShape(Circle()))
                    .equalShadow(EqualTokens.Elevation.level1)
                    .modifier(Morph(id: "orb", namespace: morph, enabled: !reduceMotion))
            }
            .buttonStyle(PressFade())
            .accessibilityLabel(strings.voiceSend)
        }
    }

    /// Press and hold from touch-down; slide left past `cancelDistance` arms cancel; drag up past `lockDistance` locks.
    private var holdGesture: some Gesture {
        DragGesture(minimumDistance: 0)
            .onChanged { value in
                if voiceState == .idle { voiceState = .held; onVoiceStart() }
                guard voiceState == .held || voiceState == .heldCancel else { return }
                if value.translation.height < -lockDistance { voiceState = .locked; return }
                voiceState = value.translation.width < -cancelDistance ? .heldCancel : .held
            }
            .onEnded { _ in
                switch voiceState {
                case .heldCancel: voiceState = .idle; onVoiceCancel()
                case .held: voiceState = .sending; onVoiceSend()
                default: break
                }
            }
    }

    // MARK: Text

    private var textBar: some View {
        let empty = text.trimmingCharacters(in: .whitespacesAndNewlines).isEmpty
        return HStack(spacing: EqualTokens.Spacing.scaleCompact) {
            TextField("", text: $text, prompt: Text(strings.placeholder).foregroundStyle(EqualTokens.Color.textPlaceholder), axis: .vertical)
                .lineLimit(1...5)
                .focused($fieldFocused)
                .equalTextStyle(EqualTokens.Text.roleInput)
                .foregroundStyle(EqualTokens.Color.textPrimary)
                .tint(EqualTokens.Color.textAction)
                .padding(.horizontal, EqualTokens.Spacing.scaleComfortable)
                .padding(.vertical, EqualTokens.Spacing.scaleCompact)
                .frame(minHeight: control)
                .background(Capsule(style: .continuous).fill(EqualTokens.Color.bgRaised))
                .overlay(Capsule(style: .continuous).strokeBorder(EqualTokens.Color.strokeMedium, lineWidth: EqualTokens.Stroke.thin))
                .equalShadow(EqualTokens.Elevation.level2)
                .modifier(Morph(id: "field", namespace: morph, enabled: !reduceMotion))
                .accessibilityLabel(strings.placeholder)

            Button {
                if empty { mode = .voice; fieldFocused = false } else { onSendText(text); text = "" }
            } label: {
                Image(dsIcon: empty ? .microphone : .arrowUp)
                    .font(.system(size: glyph, weight: .semibold))
                    .foregroundStyle(EqualTokens.Color.textOnInverse)
                    .frame(width: control, height: control)
                    .background(AssistantVoiceGradient().clipShape(Circle()))
                    .equalShadow(EqualTokens.Elevation.level1)
                    .contentTransition(.symbolEffect(.replace))
                    .modifier(Morph(id: "orb", namespace: morph, enabled: !reduceMotion))
            }
            .buttonStyle(PressFade())
            .accessibilityLabel(empty ? strings.switchToVoice : strings.send)
        }
    }

    static func format(_ t: TimeInterval) -> String {
        let s = max(0, Int(t))
        return String(format: "%d:%02d", s / 60, s % 60)
    }

    /// matchedGeometryEffect only when motion is allowed; with Reduce Motion the modes cross-fade.
    private struct Morph: ViewModifier {
        let id: String
        let namespace: Namespace.ID
        let enabled: Bool
        func body(content: Content) -> some View {
            if enabled { content.matchedGeometryEffect(id: id, in: namespace) } else { content }
        }
    }
}

// MARK: - Previews

private struct ComposerOnSheetPreview: View {
    @State var mode: AssistantComposer.Mode
    @State var text: String
    @State var state: AssistantComposer.VoiceState
    var body: some View {
        VStack {
            Spacer()
            AssistantComposer(mode: $mode, text: $text, voiceState: $state,
                              levels: [0.2, 0.5, 0.9, 0.6, 0.3, 0.8, 1, 0.4, 0.2, 0.6, 0.7, 0.3],
                              elapsed: 7)
        }
        .background(EqualTokens.Color.bgSheet)
    }
}

#Preview("Composer · voice · idle") { ComposerOnSheetPreview(mode: .voice, text: "", state: .idle) }
#Preview("Composer · voice · sending") { ComposerOnSheetPreview(mode: .voice, text: "", state: .sending) }
#Preview("Composer · voice · held") { ComposerOnSheetPreview(mode: .voice, text: "", state: .held) }
#Preview("Composer · voice · held cancel") { ComposerOnSheetPreview(mode: .voice, text: "", state: .heldCancel) }
#Preview("Composer · voice · locked") { ComposerOnSheetPreview(mode: .voice, text: "", state: .locked) }
#Preview("Composer · text · empty") { ComposerOnSheetPreview(mode: .text, text: "", state: .idle) }
#Preview("Composer · text · typing") { ComposerOnSheetPreview(mode: .text, text: "Remind me to call Ravi at 6", state: .idle) }
#Preview("Composer · voice · idle · dark") { ComposerOnSheetPreview(mode: .voice, text: "", state: .idle).preferredColorScheme(.dark) }
#Preview("Composer · voice · held cancel · dark") { ComposerOnSheetPreview(mode: .voice, text: "", state: .heldCancel).preferredColorScheme(.dark) }
#Preview("Composer · text · typing · dark") { ComposerOnSheetPreview(mode: .text, text: "Hello", state: .idle).preferredColorScheme(.dark) }

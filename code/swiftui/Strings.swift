//  Equal design system · component code for SwiftUI. This file lives in the design system repository at
//  code/swiftui/Strings.swift. Change it there: every other copy (the equal-ds plugin keeps one) is synced from it.
//  Starter code built on the generated tokens: every `EqualTokens.*` name is in dist/ios/<Style>/EqualTokens.swift.
//  code/README.md says what else it needs. A `// DS component:` line names the component a view is the code for;
//  scripts/code_index.py reads those lines into code/index.json.
//
//  Strings.swift · equal-ds SwiftUI reference kit
//
//  Every user-facing string the kit draws (workflow H: externalise every string). Each value is
//  `String(localized:defaultValue:table:comment:)` with a stable key in the "EqualKit" table, so Xcode extracts it into a
//  String Catalog (EqualKit.xcstrings) and translators see the comment. The English default is the documented text.
//  Components take these as parameter defaults; pass your own (already localised) strings to override.
//  Copy follows the Playbook: "Equal" in running text, no exclamation marks, sentence case.

import Foundation

public enum EqualKitStrings {
    private static let table = "EqualKit"

    // MARK: Composer and voice pill
    public static var voiceSend: String {
        String(localized: "equal.composer.voice.send", defaultValue: "Send voice note", table: table,
               comment: "Voice pill label and its accessibility label: hold to record a voice note for Equal")
    }
    public static var voiceSending: String {
        String(localized: "equal.composer.voice.sending", defaultValue: "Sending…", table: table,
               comment: "Voice pill label while the voice note uploads")
    }
    public static var voiceSendingAccessibility: String {
        String(localized: "equal.composer.voice.sending.a11y", defaultValue: "Sending voice note", table: table,
               comment: "VoiceOver label of the voice pill while sending")
    }
    public static var voiceHint: String {
        String(localized: "equal.composer.voice.hint", defaultValue: "Touch and hold to record. Slide left to cancel.",
               table: table, comment: "VoiceOver hint on the idle voice pill")
    }
    public static var voiceRecordAction: String {
        String(localized: "equal.composer.voice.record_action", defaultValue: "Record voice note", table: table,
               comment: "VoiceOver custom action that starts a locked recording")
    }
    public static var releaseToSend: String {
        String(localized: "equal.composer.voice.release_send", defaultValue: "Release to send, slide left to cancel",
               table: table, comment: "Caption above the pill while recording")
    }
    public static var releaseToCancel: String {
        String(localized: "equal.composer.voice.release_cancel", defaultValue: "Release to delete", table: table,
               comment: "Caption above the pill, and the words inside it, when the finger has slid far enough left to cancel")
    }
    public static var recordingReleaseSend: String {
        String(localized: "equal.composer.voice.recording_send.a11y", defaultValue: "Recording. Release to send.",
               table: table, comment: "VoiceOver label while recording")
    }
    public static var recordingReleaseCancel: String {
        String(localized: "equal.composer.voice.recording_cancel.a11y", defaultValue: "Recording. Release to cancel.",
               table: table, comment: "VoiceOver label while recording with cancel armed")
    }
    public static var slideToCancel: String {
        String(localized: "equal.composer.voice.slide_cancel", defaultValue: "Slide left to cancel", table: table,
               comment: "Inside the recording pill")
    }
    public static var deleteRecording: String {
        String(localized: "equal.composer.voice.delete", defaultValue: "Delete recording", table: table,
               comment: "Accessibility label of the bin button in a locked recording")
    }
    public static func recordingElapsed(_ time: String) -> String {
        String(localized: "equal.composer.voice.elapsed.a11y", defaultValue: "Recording, \(time)", table: table,
               comment: "VoiceOver label of a locked recording; the argument is the elapsed time, e.g. 0:07")
    }
    public static var messagePlaceholder: String {
        String(localized: "equal.composer.text.placeholder", defaultValue: "Type a message…", table: table,
               comment: "Placeholder of the composer text field")
    }
    public static var typeMessage: String {
        String(localized: "equal.composer.text.switch.a11y", defaultValue: "Type a message", table: table,
               comment: "Accessibility label of the keyboard disc that switches to typing")
    }
    public static var switchToVoice: String {
        String(localized: "equal.composer.voice.switch.a11y", defaultValue: "Switch to voice", table: table,
               comment: "Accessibility label of the mic orb when the text field is empty")
    }
    public static var send: String {
        String(localized: "equal.composer.text.send.a11y", defaultValue: "Send", table: table,
               comment: "Accessibility label of the send orb")
    }

    // MARK: Controls
    public static var loading: String {
        String(localized: "equal.common.loading", defaultValue: "Loading", table: table,
               comment: "Accessibility label or value while something loads")
    }
    public static var on: String {
        String(localized: "equal.common.on", defaultValue: "On", table: table, comment: "Accessibility value of a switch that is on")
    }
    public static var off: String {
        String(localized: "equal.common.off", defaultValue: "Off", table: table, comment: "Accessibility value of a switch that is off")
    }
    public static var checked: String {
        String(localized: "equal.common.checked", defaultValue: "Checked", table: table, comment: "Accessibility value of a ticked checkbox")
    }
    public static var notChecked: String {
        String(localized: "equal.common.not_checked", defaultValue: "Not checked", table: table,
               comment: "Accessibility value of an empty checkbox")
    }
    public static var unread: String {
        String(localized: "equal.badge.unread", defaultValue: "Unread", table: table, comment: "Accessibility label of the unread dot")
    }
    public static func unreadCount(_ count: Int) -> String {
        String(localized: "equal.badge.unread_count", defaultValue: "\(count) unread", table: table,
               comment: "Accessibility label of the unread count badge")
    }
    public static func notSentCount(_ count: Int) -> String {
        String(localized: "equal.badge.not_sent_count", defaultValue: "\(count) not sent", table: table,
               comment: "Accessibility label of the danger count badge")
    }
    public static var photo: String {
        String(localized: "equal.avatar.photo", defaultValue: "Photo", table: table, comment: "Avatar photo with no name given")
    }
    public static func savedContact(_ name: String) -> String {
        String(localized: "equal.avatar.saved_contact", defaultValue: "\(name), saved contact", table: table,
               comment: "Avatar of a person in the user's contacts")
    }
    public static var avatarDefault: String {
        String(localized: "equal.avatar.default", defaultValue: "Avatar", table: table, comment: "Avatar with no name and no photo")
    }
    public static var equalName: String {
        String(localized: "equal.brand.name", defaultValue: "Equal", table: table,
               comment: "The assistant's name (Playbook: Equal, not Equal AI, in running text)")
    }

    // MARK: Navigation
    public static var back: String {
        String(localized: "equal.nav.back", defaultValue: "Back", table: table, comment: "Accessibility label of the back chevron")
    }
    public static var equalButtonHint: String {
        String(localized: "equal.nav.equal_button.hint", defaultValue: "Opens Equal.", table: table,
               comment: "VoiceOver hint on the Equal button in the tab bar")
    }
    public static var tabChats: String {
        String(localized: "equal.nav.tab.chats", defaultValue: "Chats", table: table, comment: "Tab bar: the Chats tab")
    }
    public static var tabYou: String {
        String(localized: "equal.nav.tab.you", defaultValue: "You", table: table, comment: "Tab bar: the You (profile) tab")
    }

    // MARK: Timeline
    public static var caller: String {
        String(localized: "equal.timeline.caller", defaultValue: "Caller", table: table,
               comment: "Sender label for a caller with no saved name")
    }
    public static var speakerEqual: String {
        String(localized: "equal.timeline.speaker.equal", defaultValue: "Equal AI", table: table,
               comment: "Sender label on Equal's timeline bubbles (the DS draws Equal AI; decision D9)")
    }
    public static var speakerYou: String {
        String(localized: "equal.timeline.speaker.you", defaultValue: "You", table: table,
               comment: "Sender label on the user's own bubbles in a call")
    }

    public static func timelineMessage(sender: String, text: String) -> String {
        String(localized: "equal.timeline.message.a11y", defaultValue: "\(sender): \(text)", table: table,
               comment: "VoiceOver label of a timeline bubble: sender, then the message")
    }
    public static var newTag: String {
        String(localized: "equal.tag.new", defaultValue: "NEW", table: table,
               comment: "The New tag after a setting row title (drawn in capitals)")
    }

    // MARK: Feedback
    public static var noResultsTitle: String {
        String(localized: "equal.empty.no_results.title", defaultValue: "No results", table: table, comment: "Empty search title")
    }
    public static func noResultsMessage(_ query: String) -> String {
        String(localized: "equal.empty.no_results.message", defaultValue: "Nothing matches “\(query)”. Try another name or number.",
               table: table, comment: "Empty search message; the argument is the search text")
    }
    public static var couldntLoadThis: String {
        String(localized: "equal.error.couldnt_load", defaultValue: "Couldn’t load this", table: table,
               comment: "Generic error title when the failing thing has no name")
    }
    public static var retry: String {
        String(localized: "equal.error.retry", defaultValue: "Retry", table: table, comment: "Retry button in inline errors")
    }
    public static var tryAgain: String {
        String(localized: "equal.error.try_again", defaultValue: "Try again", table: table, comment: "Retry button on full-screen errors")
    }
    public static var emailSupport: String {
        String(localized: "equal.error.email_support", defaultValue: "Email support", table: table, comment: "Link under a prominent error")
    }
    public static var allowAccess: String {
        String(localized: "equal.error.allow_access", defaultValue: "Allow access", table: table,
               comment: "Primary button when consent was denied")
    }
    public static var needHelp: String {
        String(localized: "equal.error.need_help", defaultValue: "Need help?", table: table, comment: "Link under the consent-denied error")
    }
    public static var errorScreenTitle: String {
        String(localized: "equal.error.screen.title", defaultValue: "Couldn’t load your chats", table: table,
               comment: "Full-screen error title on first load (name what failed)")
    }
    public static var errorScreenMessage: String {
        String(localized: "equal.error.screen.message", defaultValue: "This one’s on our side. Try again in a moment.",
               table: table, comment: "Full-screen error message")
    }
    public static var offlineTitle: String {
        String(localized: "equal.error.offline.title", defaultValue: "No internet connection", table: table,
               comment: "Full-screen offline title")
    }
    public static var offlineMessage: String {
        String(localized: "equal.error.offline.message", defaultValue: "Equal needs a connection. Check your Wi-Fi or mobile data.",
               table: table, comment: "Full-screen offline message")
    }
    public static func stepOf(_ current: Int, _ total: Int) -> String {
        String(localized: "equal.progress.step_of", defaultValue: "Step \(current) of \(total)", table: table,
               comment: "Accessibility label of the multi-step progress bar")
    }
    public static func percent(_ value: Int) -> String {
        String(localized: "equal.progress.percent", defaultValue: "\(value) percent", table: table,
               comment: "Accessibility value of the multi-step progress bar")
    }
    public static var finishLater: String {
        String(localized: "equal.progress.finish_later", defaultValue: "Finish later", table: table,
               comment: "Skip link beside the onboarding progress bar")
    }

    // MARK: Sheets
    public static var close: String {
        String(localized: "equal.sheet.close", defaultValue: "Close", table: table, comment: "Accessibility label of the sheet close button")
    }
    public static var cancel: String {
        String(localized: "equal.common.cancel", defaultValue: "Cancel", table: table, comment: "Cancel button in dialogs")
    }
    public static func unmuteTitle(_ name: String) -> String {
        String(localized: "equal.sheet.unmute.title", defaultValue: "Unmute \(name)?", table: table,
               comment: "Unmute sheet title; the argument is the caller's name")
    }
    public static var unmuteBody: String {
        String(localized: "equal.sheet.unmute.body", defaultValue: "You’ll start receiving calls from this caller again.",
               table: table, comment: "Unmute sheet body")
    }
    public static var unmuteAction: String {
        String(localized: "equal.sheet.unmute.action", defaultValue: "Unmute", table: table, comment: "Unmute sheet primary action")
    }
}

/// The composer's strings in one value, so a host passes its localised set once.
public struct ComposerStrings: Sendable {
    public var voiceSend: String
    public var voiceSending: String
    public var voiceSendingAccessibility: String
    public var voiceHint: String
    public var voiceRecordAction: String
    public var releaseToSend: String
    public var releaseToCancel: String
    public var recordingReleaseSend: String
    public var recordingReleaseCancel: String
    public var slideToCancel: String
    public var deleteRecording: String
    public var recordingElapsed: @Sendable (String) -> String
    public var placeholder: String
    public var typeMessage: String
    public var switchToVoice: String
    public var send: String

    public init(voiceSend: String = EqualKitStrings.voiceSend,
                voiceSending: String = EqualKitStrings.voiceSending,
                voiceSendingAccessibility: String = EqualKitStrings.voiceSendingAccessibility,
                voiceHint: String = EqualKitStrings.voiceHint,
                voiceRecordAction: String = EqualKitStrings.voiceRecordAction,
                releaseToSend: String = EqualKitStrings.releaseToSend,
                releaseToCancel: String = EqualKitStrings.releaseToCancel,
                recordingReleaseSend: String = EqualKitStrings.recordingReleaseSend,
                recordingReleaseCancel: String = EqualKitStrings.recordingReleaseCancel,
                slideToCancel: String = EqualKitStrings.slideToCancel,
                deleteRecording: String = EqualKitStrings.deleteRecording,
                recordingElapsed: @escaping @Sendable (String) -> String = { EqualKitStrings.recordingElapsed($0) },
                placeholder: String = EqualKitStrings.messagePlaceholder,
                typeMessage: String = EqualKitStrings.typeMessage,
                switchToVoice: String = EqualKitStrings.switchToVoice,
                send: String = EqualKitStrings.send) {
        self.voiceSend = voiceSend; self.voiceSending = voiceSending; self.voiceSendingAccessibility = voiceSendingAccessibility
        self.voiceHint = voiceHint; self.voiceRecordAction = voiceRecordAction; self.releaseToSend = releaseToSend
        self.releaseToCancel = releaseToCancel; self.recordingReleaseSend = recordingReleaseSend
        self.recordingReleaseCancel = recordingReleaseCancel; self.slideToCancel = slideToCancel
        self.deleteRecording = deleteRecording; self.recordingElapsed = recordingElapsed; self.placeholder = placeholder
        self.typeMessage = typeMessage; self.switchToVoice = switchToVoice; self.send = send
    }

    /// The documented English defaults (resolved through the EqualKit string table).
    public static var standard: ComposerStrings { ComposerStrings() }
}

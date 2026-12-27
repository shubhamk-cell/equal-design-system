// Equal design system · component code for Jetpack Compose. This file lives in the design system repository at
// code/compose/Strings.kt. Change it there: every other copy (the equal-ds plugin keeps one) is synced from it.
// Starter code built on the generated tokens: every `EqualTheme.*` name is a token in dist/ (Android resources in
// dist/android/<style>/res). code/README.md says what else it needs. A `// DS component:` line names the component a
// composable is the code for; scripts/code_index.py reads those lines into code/index.json.
//
// Strings.kt · equal-ds Compose reference kit
//
// Every user-facing string the kit draws (workflow H: externalise every string). Each constant mirrors a resource in
// res/values/equal_kit_strings.xml (same name with the prefix, e.g. COMPOSER_VOICE_SEND ↔ equal_composer_voice_send), and
// the keys match the SwiftUI kit's EqualKit table and the React kit's STRINGS (dots → underscores).
// Components take these as String parameters with these constants as defaults, so a host passes
// stringResource(R.string.equal_composer_voice_send) (or its own copy) and the kit never needs an R class.
// Copy follows the Playbook: "Equal" in running text, no exclamation marks, sentence case.
package `in`.equal.ds.kit

object EqualKitStrings {
    // Composer and voice pill
    const val COMPOSER_VOICE_SEND = "Send voice note"
    const val COMPOSER_VOICE_SENDING = "Sending…"
    const val COMPOSER_VOICE_SENDING_A11Y = "Sending voice note"
    const val COMPOSER_VOICE_HINT = "Touch and hold to record. Slide left to cancel."
    const val COMPOSER_VOICE_RECORD_ACTION = "Record a voice note"
    const val COMPOSER_VOICE_RELEASE_SEND = "Release to send, slide left to cancel"
    const val COMPOSER_VOICE_RELEASE_CANCEL = "Release to delete"
    const val COMPOSER_VOICE_RECORDING = "Recording"
    const val COMPOSER_VOICE_RECORDING_CANCEL = "Recording, will cancel"
    const val COMPOSER_VOICE_SLIDE_CANCEL = "Slide left to cancel"
    const val COMPOSER_VOICE_DELETE = "Delete recording"
    const val COMPOSER_VOICE_SWITCH = "Switch to voice"
    const val COMPOSER_TEXT_PLACEHOLDER = "Type a message…"
    const val COMPOSER_TEXT_FIELD = "Message"
    const val COMPOSER_TEXT_SWITCH = "Type a message"
    const val COMPOSER_TEXT_SEND = "Send"

    // Common
    const val COMMON_LOADING = "Loading"
    const val COMMON_SELECTED = "Selected"
    const val COMMON_CANCEL = "Cancel"
    const val COMMON_DELETE = "Delete"
    const val BRAND_NAME = "Equal"
    const val AVATAR_SAVED_CONTACT = "%s, saved contact"
    const val TAG_NEW = "NEW"

    // Navigation
    const val NAV_BACK = "Back"
    const val NAV_TAB_CHATS = "Chats"
    const val NAV_TAB_YOU = "You"
    const val NAV_EQUAL_BUTTON_CLICK = "Open Equal"
    const val NAV_EQUAL_BUTTON_LONG_CLICK = "Send a voice note"

    // Timeline
    const val TIMELINE_CALLER = "Caller"
    const val TIMELINE_SPEAKER_EQUAL = "Equal AI" // the DS draws Equal AI (decision D9)
    const val TIMELINE_SPEAKER_YOU = "You"

    // Feedback
    const val ERROR_COULDNT_LOAD = "Couldn’t load this"
    const val ERROR_RETRY = "Retry"
    const val ERROR_TRY_AGAIN = "Try again"
    const val ERROR_EMAIL_SUPPORT = "Email support"
    const val ERROR_ALLOW_ACCESS = "Allow access"
    const val ERROR_NEED_HELP = "Need help?"
    const val ERROR_CONSENT_TITLE = "Allow access"
    const val ERROR_SCREEN_TITLE = "Couldn’t load your chats"
    const val ERROR_SCREEN_MESSAGE = "This one’s on our side. Try again in a moment."
    const val ERROR_OFFLINE_TITLE = "No internet connection"
    const val ERROR_OFFLINE_MESSAGE = "Equal needs a connection. Check your Wi-Fi or mobile data."
    const val PROGRESS_FINISH_LATER = "Finish later"

    // Sheets
    const val SHEET_CLOSE = "Close"
    const val SHEET_UNMUTE_BODY = "You’ll start receiving calls from this caller again."
    const val SHEET_UNMUTE_ACTION = "Unmute"
    const val SHEET_DELETE_CHAT_TITLE = "Delete this chat?"
    const val SHEET_DELETE_CHAT_BODY = "The chat and its summary will be removed from this phone."
    const val SHEET_PERMISSION_TITLE = "Notification permission required"
    const val SHEET_PERMISSION_BODY = "Turn on notifications so Equal can tell you about missed calls."
    const val SHEET_PERMISSION_ACTION = "Open settings"
    const val SHEET_PERMISSION_DISMISS = "Not now"
    const val SHEET_REVOKE_TITLE = "Revoke consent?"
    const val SHEET_REVOKE_BODY = "Equal will stop learning from your calls and log you out."
    const val SHEET_REVOKE_ACTION = "Revoke consent & log out"

    // Formatted (equal_progress_step_of = "Step %1$d of %2$d", equal_sheet_unmute_title = "Unmute %1$s?")
    fun progressStepOf(current: Int, total: Int) = "Step $current of $total"
    fun sheetUnmuteTitle(name: String) = "Unmute $name?"
}

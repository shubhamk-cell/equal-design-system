// Equal design system · component code for Jetpack Compose. This file lives in the design system repository at
// code/compose/Composer.kt. Change it there: every other copy (the equal-ds plugin keeps one) is synced from it.
// Starter code built on the generated tokens: every `EqualTheme.*` name is a token in dist/ (Android resources in
// dist/android/<style>/res). code/README.md says what else it needs. A `// DS component:` line names the component a
// composable is the code for; scripts/code_index.py reads those lines into code/index.json.
//
// Composer · Equal DS "Inputs & composer" → Assistant composer (Equal AI core: AssistantComposer + SendVoiceNoteBar).
// Spec: assets/components/assistant-composer.json. One bar, two modes; every control is 52 high, 12 apart.
// Hosts: Global MYA sheet, post-call panel, post-call sheet. Not in Messages (that is Equal bar · voice first).
package `in`.equal.ds.kit

import `in`.equal.ds.EqualTheme
import androidx.compose.animation.AnimatedContent
import androidx.compose.animation.core.Spring
import androidx.compose.animation.core.spring
import androidx.compose.animation.fadeIn
import androidx.compose.animation.fadeOut
import androidx.compose.animation.togetherWith
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.gestures.detectTapGestures
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.text.BasicTextField
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.KeyboardDoubleArrowLeft
import androidx.compose.material.icons.filled.ArrowUpward
import androidx.compose.material.icons.filled.Mic
import androidx.compose.material.icons.outlined.Delete
import androidx.compose.material.icons.outlined.Keyboard
import androidx.compose.material3.Icon
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.Immutable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.Brush
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.SolidColor
import androidx.compose.ui.input.pointer.pointerInput
import androidx.compose.ui.semantics.Role
import androidx.compose.ui.semantics.contentDescription
import androidx.compose.ui.semantics.onLongClick
import androidx.compose.ui.semantics.role
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.semantics.stateDescription
import androidx.compose.ui.tooling.preview.PreviewParameter
import androidx.compose.ui.tooling.preview.PreviewParameterProvider
import androidx.compose.ui.unit.Dp
import androidx.compose.ui.unit.dp

enum class ComposerMode { Text, Voice }

/** Text mode: Empty, Typing. Voice mode: Idle, Sending, Held, HeldCancel, Locked. */
enum class ComposerState { Empty, Typing, Idle, Sending, Held, HeldCancel, Locked }

/** Every composer control is 52 high (discs, pill, field, orb). */
private val ComposerControlHeight: Dp = 52.dp // DS: no token (Assistant composer controls 52)

/**
 * The voice gradient: vertical, three stops.
 *
 * D3 CONFLICT: the original brief's fixed rule says "Speak to Equal", #8CEA35 → #00B140 with an inset white 35% top
 * highlight and a white label; the DS (Assistant composer 31:162) says the values used here. Design decides
 * (RECONCILIATION D3); this follows the DS.
 */
@Composable
private fun voiceGradient(): Brush {
    val dark = LocalKitDarkTheme.current
    return if (dark) {
        Brush.verticalGradient(
            0f to Color(0xFF00B140), // DS: no token (feature art)
            0.288f to Color(0xFF36C739), // DS: no token (feature art)
            1f to Color(0xFFBAFF29), // DS: no token (feature art)
        )
    } else {
        Brush.verticalGradient(
            0f to Color(0xFFA3EA56), // DS: no token (feature art)
            0.288f to Color(0xFF8BD954), // DS: no token (feature art)
            1f to Color(0xFF4FAE4F), // DS: no token (feature art)
        )
    }
}

/** Cancel red: #D22F27 light, #FF6B5E dark. */
@Composable
private fun cancelRed(): Color =
    if (LocalKitDarkTheme.current) Color(0xFFFF6B5E) else Color(0xFFD22F27) // DS: no token (feature art: cancel red)

// DS component: Assistant composer
/**
 * Assistant composer. Stateless: the host owns [mode], [state] and [text] and switches them from the callbacks.
 * Voice first: keyboard disc (bg/raised, 1 stroke/medium edge, elevation.level1, 20 glyph in text/secondary) + the
 * "Send voice note" pill on the gradient (mic 20 + text.role.button in text/on-inverse, elevation.level1). Hold the
 * pill to record; slide left to cancel. Recording and locked pills are bg/raised with a 1 edge of text/action at 40%
 * (opacity.disabled); in cancel the edge is the cancel red at 60%. Held: a small caption capsule above (bg/raised, 1
 * stroke/subtle edge, padding 6 × 12, helper text in text/secondary, red in cancel), then in the pill a double chevron,
 * "Slide left to cancel" and the waveform, no timer; in cancel a bin glyph and "Release to delete" in red. Text: a
 * raised field (bg/raised, 1 stroke/medium edge, elevation.level2) + the orb on the gradient (mic when empty, send
 * when typed). The mic and the keyboard disc switch modes on one spring; Remove animations cross-fades.
 */
@Composable
fun AssistantComposer(
    mode: ComposerMode,
    state: ComposerState,
    text: String,
    onTextChange: (String) -> Unit,
    modifier: Modifier = Modifier,
    onSwitchToText: () -> Unit = {},
    onSwitchToVoice: () -> Unit = {},
    onHoldStart: () -> Unit = {},
    onHoldEnd: () -> Unit = {},
    onSend: () -> Unit = {},
    onDeleteRecording: () -> Unit = {},
    waveform: List<Float> = DemoWaveform,
    recordingTime: String = "0:04",
    strings: ComposerStrings = ComposerStrings(),
) {
    val reduceMotion = rememberReduceMotion()
    AnimatedContent(
        targetState = mode,
        transitionSpec = {
            if (reduceMotion) fadeIn() togetherWith fadeOut()
            else fadeIn(spring(stiffness = Spring.StiffnessMediumLow)) togetherWith fadeOut(spring(stiffness = Spring.StiffnessMediumLow))
        },
        modifier = modifier.fillMaxWidth(),
        label = "composerMode",
    ) { m ->
        when (m) {
            ComposerMode.Text -> TextComposer(text, onTextChange, strings, onSwitchToVoice, onSend)
            ComposerMode.Voice -> VoiceComposer(state, onSwitchToText, onHoldStart, onHoldEnd, onSend, onDeleteRecording, waveform, recordingTime, strings)
        }
    }
}

/**
 * Every string the composer draws or announces, as parameters (workflow H). Defaults are [EqualKitStrings]; a host
 * passes stringResource(R.string.equal_composer_voice_send) etc. (res/values/equal_kit_strings.xml) or its own copy.
 * [voiceLabel] / [sendingLabel] are the pill's visible labels; [voiceA11y] / [sendingA11y] what TalkBack reads.
 */
@Immutable
data class ComposerStrings(
    val voiceLabel: String = EqualKitStrings.COMPOSER_VOICE_SEND,
    val sendingLabel: String = EqualKitStrings.COMPOSER_VOICE_SENDING,
    val voiceA11y: String = EqualKitStrings.COMPOSER_VOICE_SEND,
    val sendingA11y: String = EqualKitStrings.COMPOSER_VOICE_SENDING_A11Y,
    val voiceHint: String = EqualKitStrings.COMPOSER_VOICE_HINT,
    val recordAction: String = EqualKitStrings.COMPOSER_VOICE_RECORD_ACTION,
    val releaseToSend: String = EqualKitStrings.COMPOSER_VOICE_RELEASE_SEND,
    val releaseToCancel: String = EqualKitStrings.COMPOSER_VOICE_RELEASE_CANCEL,
    val recording: String = EqualKitStrings.COMPOSER_VOICE_RECORDING,
    val recordingCancel: String = EqualKitStrings.COMPOSER_VOICE_RECORDING_CANCEL,
    val slideToCancel: String = EqualKitStrings.COMPOSER_VOICE_SLIDE_CANCEL,
    val deleteRecording: String = EqualKitStrings.COMPOSER_VOICE_DELETE,
    val switchToVoice: String = EqualKitStrings.COMPOSER_VOICE_SWITCH,
    val placeholder: String = EqualKitStrings.COMPOSER_TEXT_PLACEHOLDER,
    val field: String = EqualKitStrings.COMPOSER_TEXT_FIELD,
    val typeMessage: String = EqualKitStrings.COMPOSER_TEXT_SWITCH,
    val send: String = EqualKitStrings.COMPOSER_TEXT_SEND,
)

@Composable
private fun TextComposer(text: String, onTextChange: (String) -> Unit, strings: ComposerStrings, onMic: () -> Unit, onSend: () -> Unit) {
    val c = EqualTheme.colors
    val d = EqualTheme.dimens
    val shape = capsule()
    Row(horizontalArrangement = Arrangement.spacedBy(d.spacingScaleCompact), verticalAlignment = Alignment.Bottom) {
        BasicTextField(
            value = text,
            onValueChange = onTextChange,
            textStyle = EqualTheme.text.roleInput.copy(color = c.textPrimary),
            cursorBrush = SolidColor(c.textAction),
            maxLines = 5,
            modifier = Modifier
                .weight(1f)
                .semantics { contentDescription = strings.field },
            decorationBox = { inner ->
                Box(
                    Modifier
                        .fillMaxWidth()
                        .height(ComposerControlHeight)
                        .equalShadow(EqualElevation.Level2, shape)
                        .background(c.bgRaised, shape)
                        .border(d.strokeThin, c.strokeMedium, shape)
                        .padding(horizontal = d.spacingScaleComfortable),
                    contentAlignment = Alignment.CenterStart,
                ) {
                    if (text.isEmpty()) Text(strings.placeholder, style = EqualTheme.text.roleInput, color = c.textPlaceholder, maxLines = 1)
                    inner()
                }
            },
        )
        val typed = text.isNotBlank()
        Box(
            Modifier
                .size(ComposerControlHeight)
                .equalShadow(EqualElevation.Level1, CircleShape)
                .clip(CircleShape)
                .background(voiceGradient())
                .clickable(role = Role.Button, onClick = if (typed) onSend else onMic)
                .semantics { contentDescription = if (typed) strings.send else strings.switchToVoice },
            contentAlignment = Alignment.Center,
        ) {
            Icon(if (typed) Icons.Filled.ArrowUpward else Icons.Filled.Mic, null, tint = c.textOnInverse, modifier = Modifier.size(d.sizeIconMedium))
        }
    }
}

@Composable
private fun VoiceComposer(
    state: ComposerState,
    onKeyboard: () -> Unit,
    onHoldStart: () -> Unit,
    onHoldEnd: () -> Unit,
    onSend: () -> Unit,
    onDelete: () -> Unit,
    waveform: List<Float>,
    recordingTime: String,
    strings: ComposerStrings,
) {
    val c = EqualTheme.colors
    val d = EqualTheme.dimens
    val shape = capsule()
    when (state) {
        ComposerState.Held, ComposerState.HeldCancel -> {
            val cancel = state == ComposerState.HeldCancel
            val ink = if (cancel) cancelRed() else c.textAction // the waveform is an action-coloured glyph: text/action (D21)
            Column(verticalArrangement = Arrangement.spacedBy(d.spacingScaleSmall), horizontalAlignment = Alignment.CenterHorizontally) {
                // Caption: a small capsule on bg/raised, centred above the recording pill.
                Text(
                    if (cancel) strings.releaseToCancel else strings.releaseToSend,
                    style = EqualTheme.text.roleHelper,
                    color = if (cancel) cancelRed() else c.textSecondary,
                    modifier = Modifier
                        .background(c.bgRaised, shape)
                        .border(d.strokeThin, c.strokeSubtle, shape)
                        .padding(horizontal = d.spacingScaleCompact, vertical = d.spacingOptical6),
                )
                Row(
                    Modifier
                        .fillMaxWidth()
                        .height(ComposerControlHeight)
                        .background(c.bgRaised, shape)
                        .border(
                            d.strokeThin,
                            if (cancel) cancelRed().copy(alpha = 0.6f) // DS: no token (the cancel red at 60%)
                            else c.textAction.copy(alpha = EqualTheme.values.opacityDisabled), // text/action at opacity/disabled
                            shape,
                        )
                        .padding(horizontal = d.spacingScaleComfortable)
                        .semantics(mergeDescendants = true) { stateDescription = if (cancel) strings.recordingCancel else strings.recording },
                    verticalAlignment = Alignment.CenterVertically,
                    horizontalArrangement = Arrangement.spacedBy(d.spacingScaleCompact),
                ) {
                    // Held: a double chevron and "Slide left to cancel". Cancel: a bin and "Release to delete", in red.
                    Icon(
                        if (cancel) Icons.Outlined.Delete else Icons.Filled.KeyboardDoubleArrowLeft,
                        contentDescription = null,
                        tint = if (cancel) cancelRed() else c.textSecondary,
                        modifier = Modifier.size(d.sizeIconSmall),
                    )
                    Text(
                        if (cancel) strings.releaseToCancel else strings.slideToCancel,
                        style = EqualTheme.text.roleHelper,
                        color = if (cancel) cancelRed() else c.textSecondary,
                    )
                    Waveform(waveform, ink, Modifier.weight(1f))
                }
            }
        }
        ComposerState.Locked -> Row(horizontalArrangement = Arrangement.spacedBy(d.spacingScaleCompact), verticalAlignment = Alignment.CenterVertically) {
            Box(
                Modifier
                    .size(ComposerControlHeight)
                    .equalShadow(EqualElevation.Level1, CircleShape)
                    .background(c.bgRaised, CircleShape)
                    .border(d.strokeThin, c.strokeMedium, CircleShape)
                    .clickable(role = Role.Button, onClick = onDelete)
                    .semantics { contentDescription = strings.deleteRecording },
                contentAlignment = Alignment.Center,
            ) { Icon(Icons.Outlined.Delete, null, tint = cancelRed(), modifier = Modifier.size(d.sizeIconMedium)) }
            Row(
                Modifier
                    .weight(1f)
                    .height(ComposerControlHeight)
                    .background(c.bgRaised, shape)
                    .border(d.strokeThin, c.textAction.copy(alpha = EqualTheme.values.opacityDisabled), shape) // text/action at opacity/disabled
                    .padding(horizontal = d.spacingScaleMedium),
                verticalAlignment = Alignment.CenterVertically,
                horizontalArrangement = Arrangement.spacedBy(d.spacingScaleSmall),
            ) {
                Text(recordingTime, style = EqualTheme.text.roleStatus, color = c.textPrimary)
                Waveform(waveform, c.textAction, Modifier.weight(1f))
            }
            Box(
                Modifier
                    .size(ComposerControlHeight)
                    .equalShadow(EqualElevation.Level1, CircleShape)
                    .clip(CircleShape)
                    .background(voiceGradient())
                    .clickable(role = Role.Button, onClick = onSend)
                    .semantics { contentDescription = strings.voiceA11y },
                contentAlignment = Alignment.Center,
            ) { Icon(Icons.Filled.ArrowUpward, null, tint = c.textOnInverse, modifier = Modifier.size(d.sizeIconMedium)) }
        }
        else -> Row(horizontalArrangement = Arrangement.spacedBy(d.spacingScaleCompact), verticalAlignment = Alignment.CenterVertically) {
            // Keyboard disc
            Box(
                Modifier
                    .size(ComposerControlHeight)
                    .equalShadow(EqualElevation.Level1, CircleShape)
                    .background(c.bgRaised, CircleShape)
                    .border(d.strokeThin, c.strokeMedium, CircleShape)
                    .clickable(role = Role.Button, onClick = onKeyboard)
                    .semantics { contentDescription = strings.typeMessage },
                contentAlignment = Alignment.Center,
            ) { Icon(Icons.Outlined.Keyboard, null, tint = c.textSecondary, modifier = Modifier.size(d.sizeIconMedium)) }
            // "Send voice note" pill: hold to record.
            val sending = state == ComposerState.Sending
            Row(
                Modifier
                    .weight(1f)
                    .height(ComposerControlHeight)
                    .equalShadow(EqualElevation.Level1, shape)
                    .clip(shape)
                    .background(voiceGradient())
                    .pointerInput(sending) {
                        if (!sending) detectTapGestures(onPress = {
                            onHoldStart()
                            tryAwaitRelease()
                            onHoldEnd()
                        })
                    }
                    .semantics(mergeDescendants = true) {
                        role = Role.Button
                        contentDescription = if (sending) strings.sendingA11y else strings.voiceA11y + ". " + strings.voiceHint
                        onLongClick(label = strings.recordAction) { onHoldStart(); true }
                    }
                    .padding(horizontal = d.spacingScaleMedium),
                horizontalArrangement = Arrangement.spacedBy(d.spacingScaleSmall, Alignment.CenterHorizontally),
                verticalAlignment = Alignment.CenterVertically,
            ) {
                // Label, glyph and spinner on the voice pill: text/on-inverse (D3, D21; was bg/surface, same value).
                if (sending) EqualSpinner(color = c.textOnInverse, contentDescription = strings.sendingA11y)
                else Icon(Icons.Filled.Mic, null, tint = c.textOnInverse, modifier = Modifier.size(d.sizeIconMedium))
                Text(if (sending) strings.sendingLabel else strings.voiceLabel, style = EqualTheme.text.roleButton, color = c.textOnInverse)
            }
        }
    }
}

/** Live waveform: bars 2.5 wide, 2 apart, up to 30 high, centred. [levels] are 0…1. */
@Composable
private fun Waveform(levels: List<Float>, color: Color, modifier: Modifier = Modifier) {
    val d = EqualTheme.dimens
    Row(
        modifier.height(30.dp), // DS: no token (waveform up to 30 high)
        horizontalArrangement = Arrangement.spacedBy(d.spacingScaleXxs, Alignment.End),
        verticalAlignment = Alignment.CenterVertically,
    ) {
        levels.forEach { level ->
            Box(
                Modifier
                    .width(2.5.dp) // DS: no token (bar 2.5 wide)
                    .height((30f * level.coerceIn(0.1f, 1f)).dp) // DS: no token (max 30)
                    .background(color, capsule()),
            )
        }
    }
}

val DemoWaveform: List<Float> = listOf(0.2f, 0.5f, 0.8f, 0.4f, 0.9f, 0.6f, 0.3f, 0.7f, 1f, 0.5f, 0.3f, 0.6f, 0.8f, 0.4f, 0.2f, 0.5f, 0.7f, 0.3f)

// ── Previews ─────────────────────────────────────────────────────────────────────────────────────────────────

class ComposerStateProvider : PreviewParameterProvider<ComposerState> {
    override val values = ComposerState.entries.asSequence()
}

@KitPreviews
@Composable
private fun AssistantComposerPreview(@PreviewParameter(ComposerStateProvider::class) state: ComposerState) {
    KitPreviewSurface {
        val mode = if (state == ComposerState.Empty || state == ComposerState.Typing) ComposerMode.Text else ComposerMode.Voice
        var text by remember { mutableStateOf(if (state == ComposerState.Typing) "Remind me to call Ravi" else "") }
        AssistantComposer(mode = mode, state = state, text = text, onTextChange = { text = it })
    }
}

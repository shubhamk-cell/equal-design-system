// Equal design system · component code for Jetpack Compose. This file lives in the design system repository at
// code/compose/Feedback.kt. Change it there: every other copy (the equal-ds plugin keeps one) is synced from it.
// Starter code built on the generated tokens: every `EqualTheme.*` name is a token in dist/ (Android resources in
// dist/android/<style>/res). code/README.md says what else it needs. A `// DS component:` line names the component a
// composable is the code for; scripts/code_index.py reads those lines into code/index.json.
//
// Feedback · Equal DS "Feedback & loading", "Empty & error states" and the Toast from "Sheets, dialogs & toasts".
// Spec: toast-equal-ai.json, empty-state-equal-ai.json, error-view-equal-ai.json, error-screen-equal-ai.json,
// spinner.json, skeleton.json, progress-bar.json. Android follows iOS with Material glyphs.
package `in`.equal.ds.kit

import android.os.Build
import `in`.equal.ds.EqualBrand
import `in`.equal.ds.EqualTheme
import androidx.compose.animation.AnimatedVisibility
import androidx.compose.animation.core.LinearEasing
import androidx.compose.animation.core.RepeatMode
import androidx.compose.animation.core.animateFloat
import androidx.compose.animation.core.animateFloatAsState
import androidx.compose.animation.core.infiniteRepeatable
import androidx.compose.animation.core.rememberInfiniteTransition
import androidx.compose.animation.core.tween
import androidx.compose.animation.fadeIn
import androidx.compose.animation.fadeOut
import androidx.compose.foundation.Canvas
import androidx.compose.foundation.Image
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.BoxScope
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.offset
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.Cancel
import androidx.compose.material.icons.filled.Refresh
import androidx.compose.material.icons.filled.Search
import androidx.compose.material.icons.filled.WifiOff
import androidx.compose.material.icons.outlined.CheckCircle
import androidx.compose.material.icons.outlined.Delete
import androidx.compose.material.icons.outlined.Email
import androidx.compose.material.icons.outlined.ReportProblem
import androidx.compose.foundation.layout.widthIn
import androidx.compose.material.icons.filled.Error
import androidx.compose.material.icons.filled.Lock
import androidx.compose.material.icons.outlined.ChatBubbleOutline
import androidx.compose.material3.Icon
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.alpha
import androidx.compose.ui.draw.blur
import androidx.compose.ui.draw.clip
import androidx.compose.ui.draw.clipToBounds
import androidx.compose.ui.draw.drawWithContent
import androidx.compose.ui.draw.rotate
import androidx.compose.ui.graphics.Brush
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.StrokeCap
import androidx.compose.ui.graphics.drawscope.Stroke
import androidx.compose.ui.graphics.painter.Painter
import androidx.compose.ui.graphics.vector.ImageVector
import androidx.compose.ui.layout.ContentScale
import androidx.compose.ui.semantics.LiveRegionMode
import androidx.compose.ui.semantics.ProgressBarRangeInfo
import androidx.compose.ui.semantics.Role
import androidx.compose.ui.semantics.clearAndSetSemantics
import androidx.compose.ui.semantics.contentDescription
import androidx.compose.ui.semantics.heading
import androidx.compose.ui.semantics.liveRegion
import androidx.compose.ui.semantics.progressBarRangeInfo
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.text.style.TextDecoration
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.tooling.preview.PreviewParameter
import androidx.compose.ui.tooling.preview.PreviewParameterProvider
import androidx.compose.ui.unit.Dp
import androidx.compose.ui.unit.dp
import kotlinx.coroutines.delay

// ── Toast ────────────────────────────────────────────────────────────────────────────────────────────────────

enum class EqualToastStyle { Default, Success, Error }

// DS component: Toast · Old UI
/**
 * Toast · Old UI (DSToast): a capsule, padding 20 × 14, gap 8, a 14 glyph and Footnote Medium, both white, max 2
 * lines; elevation.toast. Default: component/toast/background with the screen's glyph (falls back to the bin, as
 * shipped, flagged). Success: + check circle. Error: component/toast/error + cancel (xmark.circle.fill).
 */
@Composable
fun EqualToast(
    message: String,
    modifier: Modifier = Modifier,
    style: EqualToastStyle = EqualToastStyle.Default,
    icon: ImageVector? = null,
) {
    val c = EqualTheme.colors
    val d = EqualTheme.dimens
    val shape = capsule()
    val glyph = icon ?: when (style) {
        EqualToastStyle.Default -> Icons.Outlined.Delete // shipped fallback (flagged: "Marked as read" shows a bin)
        EqualToastStyle.Success -> Icons.Outlined.CheckCircle
        EqualToastStyle.Error -> Icons.Filled.Cancel
    }
    Row(
        modifier = modifier
            .equalShadow(EqualElevation.Toast, shape)
            .background(if (style == EqualToastStyle.Error) c.componentToastError else c.componentToastBackground, shape)
            .padding(horizontal = d.spacingScaleComfortable, vertical = d.spacingOptical14)
            .semantics(mergeDescendants = true) { liveRegion = LiveRegionMode.Polite },
        horizontalArrangement = Arrangement.spacedBy(d.spacingScaleSmall),
        verticalAlignment = Alignment.CenterVertically,
    ) {
        Icon(glyph, contentDescription = null, tint = c.componentToastContent, modifier = Modifier.size(14.dp)) // DS: no token (toast glyph 14)
        Text(
            message,
            style = EqualTheme.text.roleHelper.copy(fontWeight = FontWeight.Medium),
            color = c.componentToastContent,
            maxLines = 2,
            overflow = TextOverflow.Ellipsis,
        )
    }
}

// DS component: Toast · Old UI
/**
 * Places a toast at the bottom of the screen it belongs to (16 sides, 20 above the bottom), keeps it 2.5 s, then
 * fades it out over motion.duration.moderate (0.3 s).
 */
@Composable
fun BoxScope.EqualToastHost(
    message: String?,
    onDismissed: () -> Unit,
    style: EqualToastStyle = EqualToastStyle.Default,
    icon: ImageVector? = null,
) {
    val d = EqualTheme.dimens
    LaunchedEffect(message) {
        if (message != null) {
            delay(2500) // DS: no token (toast stays 2.5 s)
            onDismissed()
        }
    }
    AnimatedVisibility(
        visible = message != null,
        enter = fadeIn(tween(EqualTheme.motion.durationModerate)),
        exit = fadeOut(tween(EqualTheme.motion.durationModerate)),
        modifier = Modifier
            .align(Alignment.BottomCenter)
            .padding(start = d.spacingScaleMedium, end = d.spacingScaleMedium, bottom = d.spacingScaleComfortable),
    ) {
        EqualToast(message.orEmpty(), style = style, icon = icon)
    }
}

// ── Spinner ──────────────────────────────────────────────────────────────────────────────────────────────────

// DS component: Spinner
/**
 * Spinner (Messages EqualSpinner): an arc (trim 0.72) with a 2 round stroke, one turn per second, drawn at 18 inside a
 * 20 frame. With Remove animations on it holds still. Equal AI uses the system progress indicator instead.
 */
@Composable
fun EqualSpinner(modifier: Modifier = Modifier, color: Color = EqualTheme.colors.textPrimary, contentDescription: String = EqualKitStrings.COMMON_LOADING) {
    val d = EqualTheme.dimens
    val reduceMotion = rememberReduceMotion()
    val turn = rememberInfiniteTransition(label = "spinner")
    val angle by turn.animateFloat(
        initialValue = 0f,
        targetValue = 360f,
        animationSpec = infiniteRepeatable(tween(1000, easing = LinearEasing)), // DS: no token (one turn per second)
        label = "spinnerAngle",
    )
    val stroke = d.strokeThick
    Box(
        modifier
            .size(d.sizeIconMedium)
            .semantics { this.contentDescription = contentDescription },
        contentAlignment = Alignment.Center,
    ) {
        Canvas(Modifier.size(18.dp).rotate(if (reduceMotion) 0f else angle)) { // DS: no token (arc drawn at 18)
            drawArc(
                color = color,
                startAngle = -90f,
                sweepAngle = 360f * 0.72f, // DS: trim 0.72
                useCenter = false,
                style = Stroke(width = stroke.toPx(), cap = StrokeCap.Round),
            )
        }
    }
}

// ── Skeleton ─────────────────────────────────────────────────────────────────────────────────────────────────

enum class EqualSkeletonShape { Bar, Circle, Block, ShimmerBar }

// DS component: Skeleton
/**
 * Skeleton, in component/skeleton/fill in both brands (D21). Messages (EqualSkeleton): Bar (capsule), Circle, Block
 * (radius 8) that pulse to 60% (opacity.muted), no shimmer. Equal AI: capsule bars and radius-16 blocks with a white
 * shimmer band (85% light, 14% dark), 0.7 of the width, sweeping every 1.3 s. Remove animations: static shapes.
 */
@Composable
fun EqualSkeleton(
    shape: EqualSkeletonShape,
    modifier: Modifier = Modifier,
    width: Dp? = null,
    height: Dp = EqualTheme.dimens.spacingScaleCompact,
) {
    val c = EqualTheme.colors
    val d = EqualTheme.dimens
    val brand = LocalKitBrand.current
    val dark = LocalKitDarkTheme.current
    val reduceMotion = rememberReduceMotion()
    val equalAi = shape == EqualSkeletonShape.ShimmerBar || brand == EqualBrand.EqualAi
    val outline = when (shape) {
        EqualSkeletonShape.Circle -> CircleShape
        EqualSkeletonShape.Block -> RoundedCornerShape(if (equalAi) d.radiusScaleM else d.radiusScaleS)
        EqualSkeletonShape.Bar, EqualSkeletonShape.ShimmerBar -> capsule()
    }
    val fill = c.componentSkeletonFill // one skeleton token in both brands; only the motion differs
    val transition = rememberInfiniteTransition(label = "skeleton")
    val pulse by transition.animateFloat(
        initialValue = 1f,
        targetValue = EqualTheme.values.opacityMuted,
        animationSpec = infiniteRepeatable(tween(EqualTheme.motion.durationLoop), RepeatMode.Reverse),
        label = "skeletonPulse",
    )
    val sweep by transition.animateFloat(
        initialValue = -0.7f, // the 0.7-wide band starts fully off the leading edge
        targetValue = 1f,
        animationSpec = infiniteRepeatable(tween(1300, easing = LinearEasing)), // DS: no token (shimmer every 1.3 s)
        label = "skeletonSweep",
    )
    val band = Color.White.copy(alpha = if (dark) 0.14f else 0.85f) // DS: no token (shimmer 85% light / 14% dark)

    Box(
        modifier
            .then(if (width != null) Modifier.width(width) else Modifier.fillMaxWidth())
            .then(if (shape == EqualSkeletonShape.Circle) Modifier.size(width ?: height) else Modifier.height(height))
            .clip(outline)
            .alpha(if (!equalAi && !reduceMotion) pulse else 1f)
            .background(fill)
            .drawWithContent {
                drawContent()
                if (equalAi && !reduceMotion) {
                    val bandW = size.width * 0.7f // DS: band is 0.7 of the width
                    val x = sweep * size.width
                    drawRect(
                        brush = Brush.horizontalGradient(listOf(Color.Transparent, band, Color.Transparent), startX = x, endX = x + bandW),
                    )
                }
            }
            .clearAndSetSemantics { },
    )
}

// DS component: Skeleton row
/**
 * Skeleton row (Messages · NEW): a 60 circle (the chat-list avatar, so it lines up with Chat row) and two pills
 * (140 × 12, full × 10), 12 apart, padding 16 × 12: 84 high.
 */
@Composable
fun SkeletonRow(modifier: Modifier = Modifier, avatar: Boolean = true, contentDescription: String = EqualKitStrings.COMMON_LOADING) {
    val d = EqualTheme.dimens
    Row(
        modifier
            .fillMaxWidth()
            .padding(horizontal = d.spacingScaleMedium, vertical = d.spacingScaleCompact)
            .semantics { this.contentDescription = contentDescription },
        horizontalArrangement = Arrangement.spacedBy(d.spacingScaleCompact),
        verticalAlignment = Alignment.CenterVertically,
    ) {
        if (avatar) EqualSkeleton(EqualSkeletonShape.Circle, width = d.sizeAvatarChatList)
        Column(Modifier.weight(1f), verticalArrangement = Arrangement.spacedBy(d.spacingScaleCompact)) {
            EqualSkeleton(EqualSkeletonShape.Bar, width = 140.dp, height = d.spacingScaleCompact) // DS: no token (bar 140)
            EqualSkeleton(EqualSkeletonShape.Bar, height = d.spacingOptical10)
        }
    }
}

// ── Progress bar ─────────────────────────────────────────────────────────────────────────────────────────────

// DS component: Progress bar
/**
 * Progress bar · Equal AI (MultiStepProgressBar): one 4-tall capsule per step, 4 apart, padding 16 × 8; unfilled track
 * fill/medium; done steps full and the active step filled to [stepProgress] in button/primary (animates 0.3 s).
 * Options: Finish later (caption medium in text/secondary) and a trailing action.
 */
@Composable
fun MultiStepProgressBar(
    steps: Int,
    currentStep: Int,
    modifier: Modifier = Modifier,
    stepProgress: Float = 1f,
    onFinishLater: (() -> Unit)? = null,
    finishLaterLabel: String = EqualKitStrings.PROGRESS_FINISH_LATER,
    stepDescription: String = EqualKitStrings.progressStepOf(currentStep + 1, steps),
    trailing: (@Composable () -> Unit)? = null,
) {
    val c = EqualTheme.colors
    val d = EqualTheme.dimens
    val reduceMotion = rememberReduceMotion()
    val active by animateFloatAsState(
        targetValue = stepProgress.coerceIn(0f, 1f),
        animationSpec = tween(if (reduceMotion) 0 else EqualTheme.motion.durationModerate),
        label = "progressStep",
    )
    val overall = (currentStep + stepProgress) / steps
    Row(
        modifier
            .fillMaxWidth()
            .padding(horizontal = d.spacingScaleMedium, vertical = d.spacingScaleSmall)
            .semantics(mergeDescendants = true) {
                progressBarRangeInfo = ProgressBarRangeInfo(overall.coerceIn(0f, 1f), 0f..1f, steps)
                contentDescription = stepDescription
            },
        verticalAlignment = Alignment.CenterVertically,
        horizontalArrangement = Arrangement.spacedBy(d.spacingScaleSmall),
    ) {
        Row(Modifier.weight(1f), horizontalArrangement = Arrangement.spacedBy(d.spacingScaleXs)) {
            repeat(steps) { i ->
                val fraction = when {
                    i < currentStep -> 1f
                    i == currentStep -> active
                    else -> 0f
                }
                Box(
                    Modifier
                        .weight(1f)
                        .height(4.dp) // DS: no token (step capsule 4 tall)
                        .clip(capsule())
                        .background(c.fillMedium), // the unfilled track (D21)
                ) {
                    Box(Modifier.fillMaxWidth(fraction).height(4.dp).background(c.buttonPrimary, capsule())) // DS: no token (4 tall)
                }
            }
        }
        if (onFinishLater != null) {
            Text(
                finishLaterLabel,
                style = EqualTheme.text.scaleAndroidLabelMedium.copy(fontWeight = FontWeight.Medium),
                color = c.textSecondary, // supporting copy, never faded text (D21)
                modifier = Modifier.minTapHeight().clickable(role = Role.Button, onClick = onFinishLater).padding(top = d.spacingScaleSmall),
            )
        }
        trailing?.invoke()
    }
}

// ── Empty state ──────────────────────────────────────────────────────────────────────────────────────────────

/**
 * Empty state · Old UI (EmptyStateView): art at its size, 10 above the title; title Title 3 SemiBold (cardTitle) in
 * text/primary; description in text/secondary, centred; optional full-width Regular (48) primary CTA 8 above; text
 * and action 32 from the screen edges (spacing.scale.xl). Icon art is tinted
 * text/secondary; 3D art comes from the Illustrations library (light/dark).
 */
/** State kinds and sizes (DS 2.6.0, D23). */
enum class EqualStateKind { Empty, Error, NoInternet, Permission }
enum class EqualStateSize { Full, Inline }

// DS component: State
/**
 * State (DS 2.6.0, D23): the one look for empty, error, no-internet and permission states, in both apps. Full: art at
 * size/layout/state-art (160), block-gap 24, title (sheetTitle, text/primary), title-gap 8, body (description,
 * text/secondary), block-gap 24, a Primary Regular that fits its label. Inline: the kind's icon, 24 in text/secondary,
 * in a 64 tile (illustration/small) on bg/fill with radius/layout/card. Centred, text at most state-text-width (320).
 * Never red, never pinned. New screens use this, not EmptyState / ErrorView / ErrorScreen, which record what ships.
 */
@Composable
fun EqualState(
    kind: EqualStateKind,
    title: String,
    description: String,
    modifier: Modifier = Modifier,
    size: EqualStateSize = EqualStateSize.Full,
    art: (@Composable () -> Unit)? = null,
    actionLabel: String? = null,
    onAction: () -> Unit = {},
) {
    val c = EqualTheme.colors
    val d = EqualTheme.dimens
    val icon = when (kind) {
        EqualStateKind.Empty -> Icons.Outlined.ChatBubbleOutline
        EqualStateKind.Error -> Icons.Filled.Error
        EqualStateKind.NoInternet -> Icons.Filled.WifiOff
        EqualStateKind.Permission -> Icons.Filled.Lock
    }
    Column(
        modifier.fillMaxWidth()
            .padding(horizontal = d.spacingLayoutScreenMargin,
                     vertical = if (size == EqualStateSize.Full) d.spacingLayoutSectionSpacing else d.spacingLayoutCardPadding),
        horizontalAlignment = Alignment.CenterHorizontally,
    ) {
        if (size == EqualStateSize.Full && art != null) {
            Box(Modifier.size(d.sizeLayoutStateArt), contentAlignment = Alignment.Center) { art() }
        } else {
            Box(
                Modifier.size(d.sizeIllustrationSmall).background(c.bgFill, RoundedCornerShape(d.radiusLayoutCard)),
                contentAlignment = Alignment.Center,
            ) { Icon(icon, contentDescription = null, tint = c.textSecondary, modifier = Modifier.size(d.sizeIconLarge)) }
        }
        Spacer(Modifier.height(d.spacingLayoutBlockGap))
        Column(Modifier.widthIn(max = d.sizeLayoutStateTextWidth), horizontalAlignment = Alignment.CenterHorizontally) {
            Text(title, style = EqualTheme.text.roleSheetTitle, color = c.textPrimary, textAlign = TextAlign.Center, modifier = Modifier.semantics { heading() })
            Spacer(Modifier.height(d.spacingLayoutTitleGap))
            Text(description, style = EqualTheme.text.roleDescription, color = c.textSecondary, textAlign = TextAlign.Center)
        }
        if (actionLabel != null) {
            Spacer(Modifier.height(d.spacingLayoutBlockGap))
            EqualButton(actionLabel, onAction, size = EqualButtonSize.Regular)
        }
    }
}

// DS component: Empty state · Old UI
/** Retired by D23 for new screens (use EqualState); records what the app ships today. */
@Composable
fun EmptyState(
    title: String,
    modifier: Modifier = Modifier,
    description: String? = null,
    art: (@Composable () -> Unit)? = null,
    actionLabel: String? = null,
    onAction: () -> Unit = {},
) {
    val c = EqualTheme.colors
    val d = EqualTheme.dimens
    Column(
        modifier.fillMaxWidth().padding(horizontal = d.spacingScaleXl), // text and action 32 from the screen edges
        horizontalAlignment = Alignment.CenterHorizontally,
    ) {
        if (art != null) {
            art()
            Spacer(Modifier.height(d.spacingOptical10))
        }
        Text(title, style = EqualTheme.text.roleCardTitle, color = c.textPrimary, textAlign = TextAlign.Center, modifier = Modifier.semantics { heading() })
        if (description != null) {
            Spacer(Modifier.height(d.spacingScaleSmall))
            Text(description, style = EqualTheme.text.roleRowBody, color = c.textSecondary, textAlign = TextAlign.Center)
        }
        if (actionLabel != null) {
            Spacer(Modifier.height(d.spacingScaleSmall))
            EqualButton(actionLabel, onAction, size = EqualButtonSize.Regular, fullWidth = true)
        }
    }
}

// DS helper: the stand-in glyph art of Empty state · Old UI
/** Icon art for empty and error states: a Material glyph in text/secondary (text/muted is deprecated; never faded, D21). */
@Composable
fun StateIconArt(icon: ImageVector, size: Dp = 60.dp) { // DS: no token (No results glyph 60)
    Icon(icon, contentDescription = null, tint = EqualTheme.colors.textSecondary, modifier = Modifier.size(size))
}

// ── Error view ───────────────────────────────────────────────────────────────────────────────────────────────

enum class ErrorViewKind { Legacy, Prominent, Search, ConsentDenied }

// DS component: Error view · Old UI
/**
 * Error view · Old UI; every kind sits 32 from the sides. Legacy: triangle 60 in text/secondary, title (default
 * "Error"), message in text/secondary,
 * full-width Retry capsule: fill/danger-subtle behind, feedback/error edge, glyph and label (the app ships system red
 * 12% with a red edge, off-token; status colours come from the feedback tokens, D21). Prominent: art 180, title, message
 * (Body role) in text/secondary, a Regular (48) primary button, full width, 16 from the screen edges and 28 below the
 * message, then the underlined "Email Support" (Callout SemiBold, a 16 mail glyph before it, padding 20). With
 * [pattern] the art sits centred in a full-width band 442 high, the pattern behind it at 40% (opacity.disabled), 20
 * above the title. Search: triangle 30 in text/secondary, body message,
 * Small primary "Retry" at hug width; 32 sides, 60 top. Consent denied: art 220, Title 1 Bold, callout in
 * text/secondary, "Allow Access", underlined "Need help?".
 */
@Composable
fun ErrorView(
    kind: ErrorViewKind,
    message: String,
    onRetry: () -> Unit,
    modifier: Modifier = Modifier,
    title: String? = null,
    art: (@Composable () -> Unit)? = null,
    onHelp: () -> Unit = {},
    actionLabel: String? = null, // default: Retry, Try again (Prominent) or Allow access (ConsentDenied)
    helpLabel: String? = null, // default: Email support (Prominent) or Need help? (ConsentDenied)
    pattern: Painter? = null, // Prominent only: the BackgroundErrorPattern image behind the art
) {
    val c = EqualTheme.colors
    val d = EqualTheme.dimens
    when (kind) {
        ErrorViewKind.Legacy -> Column(
            modifier.fillMaxWidth().padding(horizontal = d.spacingScaleXl, vertical = d.spacingLayoutScreenMargin),
            horizontalAlignment = Alignment.CenterHorizontally,
            verticalArrangement = Arrangement.spacedBy(d.spacingScaleSmall),
        ) {
            StateIconArt(Icons.Outlined.ReportProblem)
            Text(title ?: EqualKitStrings.ERROR_COULDNT_LOAD, style = EqualTheme.text.roleCardTitle, color = c.textPrimary, modifier = Modifier.semantics { heading() })
            Text(message, style = EqualTheme.text.roleRowBody, color = c.textSecondary, textAlign = TextAlign.Center)
            Row(
                Modifier
                    .fillMaxWidth()
                    .minTapHeight()
                    .clip(capsule())
                    .background(c.fillDangerSubtle, capsule())
                    .border(d.strokeThin, c.feedbackError, capsule())
                    .clickable(role = Role.Button, onClick = onRetry)
                    .padding(d.spacingScaleCompact),
                horizontalArrangement = Arrangement.spacedBy(d.spacingScaleSmall, Alignment.CenterHorizontally),
                verticalAlignment = Alignment.CenterVertically,
            ) {
                Icon(Icons.Filled.Refresh, null, tint = c.feedbackError, modifier = Modifier.size(d.sizeIconMedium))
                Text(actionLabel ?: EqualKitStrings.ERROR_RETRY, style = EqualTheme.text.roleButton, color = c.feedbackError)
            }
        }
        ErrorViewKind.Prominent, ErrorViewKind.ConsentDenied -> Column(
            modifier.fillMaxWidth(),
            horizontalAlignment = Alignment.CenterHorizontally,
        ) {
            val prominent = kind == ErrorViewKind.Prominent
            val artSize = if (prominent) 180.dp else 220.dp // DS: no token (art 180 / 220)
            if (prominent && pattern != null) {
                // The pattern band: full width, the art centred on it, the pattern at 40% behind.
                Box(
                    Modifier.fillMaxWidth().height(442.dp).clipToBounds(), // DS: no token (the pattern band, 442 of the 552 art)
                    contentAlignment = Alignment.Center,
                ) {
                    Image(
                        pattern,
                        contentDescription = null,
                        contentScale = ContentScale.Crop,
                        alignment = Alignment.TopCenter,
                        modifier = Modifier.matchParentSize().alpha(EqualTheme.values.opacityDisabled),
                    )
                    Box(Modifier.size(artSize), contentAlignment = Alignment.Center) {
                        art?.invoke() ?: StateIconArt(Icons.Outlined.ReportProblem, d.sizeIllustrationSmall)
                    }
                }
                Spacer(Modifier.height(d.spacingScaleComfortable))
            } else {
                Box(Modifier.size(artSize), contentAlignment = Alignment.Center) {
                    art?.invoke() ?: StateIconArt(Icons.Outlined.ReportProblem, d.sizeIllustrationSmall)
                }
                Spacer(Modifier.height(d.spacingScaleMedium))
            }
            // The text block is 32 from the screen edges.
            Column(Modifier.fillMaxWidth().padding(horizontal = d.spacingScaleXl), horizontalAlignment = Alignment.CenterHorizontally) {
                Text(
                    title ?: if (prominent) EqualKitStrings.ERROR_COULDNT_LOAD else EqualKitStrings.ERROR_CONSENT_TITLE, // never "Something went wrong" alone (Playbook)
                    style = if (kind == ErrorViewKind.ConsentDenied) EqualTheme.text.roleScreenTitle else EqualTheme.text.roleSheetTitle,
                    color = c.textPrimary,
                    textAlign = TextAlign.Center,
                    modifier = Modifier.semantics { heading() },
                )
                Spacer(Modifier.height(d.spacingScaleSmall))
                Text(message, style = if (prominent) EqualTheme.text.roleBody else EqualTheme.text.roleDescription, color = c.textSecondary, textAlign = TextAlign.Center)
            }
            Spacer(Modifier.height(if (prominent) d.spacingOptical28 else d.spacingScaleXl))
            if (prominent) {
                // The Prominent action: Regular (48), full width, 16 from the screen edges.
                EqualButton(
                    actionLabel ?: EqualKitStrings.ERROR_TRY_AGAIN,
                    onRetry,
                    modifier = Modifier.padding(horizontal = d.spacingLayoutScreenMargin),
                    size = EqualButtonSize.Regular,
                    fullWidth = true,
                )
                Row(
                    Modifier.minTapHeight().clickable(role = Role.Button, onClick = onHelp).padding(d.spacingScaleComfortable),
                    horizontalArrangement = Arrangement.spacedBy(d.spacingScaleSmall),
                    verticalAlignment = Alignment.CenterVertically,
                ) {
                    Icon(Icons.Outlined.Email, contentDescription = null, tint = c.textPrimary, modifier = Modifier.size(d.sizeIconSmall))
                    // Callout SemiBold (16 SemiBold): the Material TitleMedium step of the Android scale, underlined.
                    Text(
                        helpLabel ?: EqualKitStrings.ERROR_EMAIL_SUPPORT,
                        style = EqualTheme.text.scaleAndroidTitleMedium.copy(textDecoration = TextDecoration.Underline),
                        color = c.textPrimary,
                    )
                }
            } else {
                EqualButton(actionLabel ?: EqualKitStrings.ERROR_ALLOW_ACCESS, onRetry, modifier = Modifier.padding(horizontal = d.spacingScaleXl), fullWidth = true)
                Text(
                    helpLabel ?: EqualKitStrings.ERROR_NEED_HELP,
                    style = EqualTheme.text.roleButton.copy(textDecoration = TextDecoration.Underline),
                    color = c.textPrimary,
                    modifier = Modifier.minTapHeight().clickable(role = Role.Button, onClick = onHelp).padding(d.spacingScaleComfortable),
                )
            }
        }
        ErrorViewKind.Search -> Column(
            modifier.fillMaxWidth().padding(start = d.spacingScaleXl, end = d.spacingScaleXl, top = 60.dp), // DS: no token (60 top)
            horizontalAlignment = Alignment.CenterHorizontally,
            verticalArrangement = Arrangement.spacedBy(d.spacingScaleMedium),
        ) {
            // Ships raw #858484 / #B8B8B8; a glyph on its own takes text/secondary (D21).
            Icon(Icons.Outlined.ReportProblem, null, tint = c.textSecondary, modifier = Modifier.size(30.dp)) // DS: no token (triangle 30)
            Text(message, style = EqualTheme.text.roleBody, color = c.textPrimary, textAlign = TextAlign.Center)
            EqualButton(actionLabel ?: EqualKitStrings.ERROR_RETRY, onRetry, size = EqualButtonSize.Small)
        }
    }
}

// ── Error screen ─────────────────────────────────────────────────────────────────────────────────────────────

enum class ErrorScreenKind { SomethingWentWrong, NoInternet }

// DS component: Error screen · Old UI
/**
 * Error screen · Old UI (ErrorStateScreen), the full-screen first-load error: 3D art 192 (no-internet or generic),
 * 10 to the text; title Title 2 SemiBold in text/primary, message in text/secondary, 8 apart, 32 from the sides; a
 * full-width Regular (48) "Try again" in a 16-padded area; a lime 28% glow (272 circle; Figma's layer blur 150, a
 * blur radius of 75 on iOS and the web) rising from the bottom. TalkBack announces the title.
 */
@Composable
fun ErrorScreen(
    kind: ErrorScreenKind,
    onRetry: () -> Unit,
    modifier: Modifier = Modifier,
    art: (@Composable () -> Unit)? = null,
    // Copy shared by all three kits (Playbook patterns.error: name what failed, then the way forward; copy_lint clean).
    title: String = if (kind == ErrorScreenKind.NoInternet) EqualKitStrings.ERROR_OFFLINE_TITLE else EqualKitStrings.ERROR_SCREEN_TITLE,
    message: String = if (kind == ErrorScreenKind.NoInternet) EqualKitStrings.ERROR_OFFLINE_MESSAGE else EqualKitStrings.ERROR_SCREEN_MESSAGE,
    retryLabel: String = EqualKitStrings.ERROR_TRY_AGAIN,
) {
    val c = EqualTheme.colors
    val d = EqualTheme.dimens
    Box(modifier.fillMaxSize().background(c.bgPrimary)) {
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.S) {
            Box(
                Modifier
                    .align(Alignment.BottomCenter)
                    .offset(y = 136.dp) // DS: no token (half the 272 glow below the edge)
                    .size(272.dp) // DS: no token (glow 272)
                    // DS: no token (Figma's layer blur 150 is a Gaussian sigma of 75, the 75 radius iOS and the web use;
                    // Android turns a blur radius into sigma as 0.57735 × radius + 0.5, so the same glow is 129).
                    .blur(129.dp)
                    .background(c.brandLime.copy(alpha = 0.28f), CircleShape), // DS: no token (28%)
            )
        }
        Column(
            Modifier.align(Alignment.Center).fillMaxWidth().padding(horizontal = d.spacingScaleXl), // title and message 32 from the sides
            horizontalAlignment = Alignment.CenterHorizontally,
        ) {
            Box(Modifier.size(192.dp), contentAlignment = Alignment.Center) { // DS: no token (art 192)
                art?.invoke() ?: StateIconArt(if (kind == ErrorScreenKind.NoInternet) Icons.Filled.WifiOff else Icons.Outlined.ReportProblem, d.sizeIllustrationMedium)
            }
            Spacer(Modifier.height(d.spacingOptical10))
            Text(
                title,
                style = EqualTheme.text.roleSheetTitle.copy(fontWeight = FontWeight.SemiBold),
                color = c.textPrimary,
                textAlign = TextAlign.Center,
                modifier = Modifier.semantics { heading(); liveRegion = LiveRegionMode.Assertive },
            )
            Spacer(Modifier.height(d.spacingScaleSmall))
            Text(message, style = EqualTheme.text.roleBody, color = c.textSecondary, textAlign = TextAlign.Center)
        }
        Box(Modifier.align(Alignment.BottomCenter).fillMaxWidth().padding(d.spacingScaleMedium)) {
            EqualButton(retryLabel, onRetry, fullWidth = true, size = EqualButtonSize.Regular)
        }
    }
}

// ── Previews ─────────────────────────────────────────────────────────────────────────────────────────────────

class ToastStyleProvider : PreviewParameterProvider<EqualToastStyle> {
    override val values = EqualToastStyle.entries.asSequence()
}

@KitPreviews
@Composable
private fun ToastPreview(@PreviewParameter(ToastStyleProvider::class) style: EqualToastStyle) {
    KitPreviewSurface { EqualToast(if (style == EqualToastStyle.Error) "Couldn't mark as read" else "Marked as read", style = style) }
}

@KitPreviews
@Composable
private fun SpinnerSkeletonPreview(@PreviewParameter(BoolProvider::class) messages: Boolean) {
    KitPreviewSurface(if (messages) EqualBrand.Messages else EqualBrand.EqualAi) {
        Column(verticalArrangement = Arrangement.spacedBy(EqualTheme.dimens.spacingScaleCompact)) {
            EqualSpinner()
            EqualSkeletonShape.entries.forEach { EqualSkeleton(it, width = if (it == EqualSkeletonShape.Circle) EqualTheme.dimens.sizeAvatarList else null) }
            EqualSkeleton(EqualSkeletonShape.Block, height = EqualTheme.dimens.sizeIllustrationSmall)
            SkeletonRow()
        }
    }
}

class StepProvider : PreviewParameterProvider<Int> {
    override val values = sequenceOf(0, 1, 2)
}

@KitPreviews
@Composable
private fun ProgressPreview(@PreviewParameter(StepProvider::class) step: Int) {
    KitPreviewSurface {
        Column {
            MultiStepProgressBar(steps = 3, currentStep = step, stepProgress = 0.5f)
            MultiStepProgressBar(steps = 3, currentStep = step, stepProgress = 0.5f, onFinishLater = {}) {
                EqualButton("Tutorial", {}, kind = EqualButtonKind.Tonal, size = EqualButtonSize.Small)
            }
        }
    }
}

@KitPreviews
@Composable
private fun EmptyStatePreview(@PreviewParameter(BoolProvider::class) withArt: Boolean) {
    KitPreviewSurface {
        EmptyState(
            title = "No results",
            description = "Try a different name or number.",
            art = if (withArt) ({ StateIconArt(Icons.Filled.Search) }) else null,
            actionLabel = if (withArt) null else "Add an address",
        )
    }
}

class ErrorViewKindProvider : PreviewParameterProvider<ErrorViewKind> {
    override val values = ErrorViewKind.entries.asSequence()
}

@KitPreviews
@Composable
private fun ErrorViewPreview(@PreviewParameter(ErrorViewKindProvider::class) kind: ErrorViewKind) {
    KitPreviewSurface { ErrorView(kind, "We couldn't load your instructions.", onRetry = {}) }
}

class ErrorScreenKindProvider : PreviewParameterProvider<ErrorScreenKind> {
    override val values = ErrorScreenKind.entries.asSequence()
}

@KitPreviews
@Composable
private fun ErrorScreenPreview(@PreviewParameter(ErrorScreenKindProvider::class) kind: ErrorScreenKind) {
    EqualKitTheme { ErrorScreen(kind, onRetry = {}) }
}

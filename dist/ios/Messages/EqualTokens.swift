// Equal design tokens for Equal AI with Messages+revamp on iOS.
// Generated from the Figma export of 2026-12-30T10:33:11.823Z by scripts/ingest.py. Do not edit.
// Lengths are points. Durations are seconds. Colours follow the light or dark appearance.
// swiftlint:disable all

import SwiftUI
import UIKit

public enum EqualTokens {
    public struct TextStyle {
        public let fontFamily: String
        public let fontSize: CGFloat
        public let lineHeight: CGFloat
        public let weight: SwiftUI.Font.Weight
        public let italic: Bool
        /// Letter spacing in points.
        public let tracking: CGFloat
    }

    public struct Shadow {
        public let color: SwiftUI.Color
        public let x: CGFloat
        public let y: CGFloat
        public let blur: CGFloat
        public let spread: CGFloat
        public let inset: Bool
    }

    static func color(_ light: UInt32, _ lightAlpha: Double, dark: UInt32, _ darkAlpha: Double) -> SwiftUI.Color {
        SwiftUI.Color(UIColor { traits in
            let isDark = traits.userInterfaceStyle == .dark
            let hex = isDark ? dark : light
            return UIColor(red: CGFloat((hex >> 16) & 0xFF) / 255, green: CGFloat((hex >> 8) & 0xFF) / 255, blue: CGFloat(hex & 0xFF) / 255,
                           alpha: CGFloat(isDark ? darkAlpha : lightAlpha))
        })
    }

    public enum Brand {
        /// brand.action.light
        public static let actionLight = EqualTokens.color(0x007A2C, 1, dark: 0x007A2C, 1)
        /// brand.action.dark
        public static let actionDark = EqualTokens.color(0x1FD661, 1, dark: 0x1FD661, 1)
        /// brand.action.light-08
        public static let actionLight08 = EqualTokens.color(0x007A2C, 0.08, dark: 0x007A2C, 0.08)
        /// brand.action.dark-08
        public static let actionDark08 = EqualTokens.color(0x1FD661, 0.08, dark: 0x1FD661, 0.08)
        /// brand.action.light-16
        public static let actionLight16 = EqualTokens.color(0x007A2C, 0.16, dark: 0x007A2C, 0.16)
        /// brand.action.dark-16
        public static let actionDark16 = EqualTokens.color(0x1FD661, 0.16, dark: 0x1FD661, 0.16)
        /// brand.action.light-36
        public static let actionLight36 = EqualTokens.color(0x007A2C, 0.36, dark: 0x007A2C, 0.36)
        /// brand.action.dark-36
        public static let actionDark36 = EqualTokens.color(0x1FD661, 0.36, dark: 0x1FD661, 0.36)
        /// brand.unread-fill.light
        public static let unreadFillLight = EqualTokens.color(0x007A2C, 0.08, dark: 0x007A2C, 0.08)
        /// brand.unread-fill.dark
        public static let unreadFillDark = EqualTokens.color(0x1FD661, 0.08, dark: 0x1FD661, 0.08)
        /// brand.component.button.pressed-opacity
        public static let componentButtonPressedOpacity: Double = 1
        /// brand.component.button.pressed-overlay
        public static let componentButtonPressedOverlay: Double = 1
        /// brand.component.button.loading-shows-label
        public static let componentButtonLoadingShowsLabel: Bool = false
        /// brand.component.button.label-style-regular
        public static let componentButtonLabelStyleRegular: SwiftUI.Font.Weight = .semibold
        /// brand.component.button.label-style-large
        public static let componentButtonLabelStyleLarge: SwiftUI.Font.Weight = .semibold
        /// brand.component.button.label-size-regular
        public static let componentButtonLabelSizeRegular: CGFloat = 15
        /// brand.component.button.padding-h-mini
        public static let componentButtonPaddingHMini: CGFloat = 20
        /// brand.component.button.padding-h-small
        public static let componentButtonPaddingHSmall: CGFloat = 16
        /// brand.component.button.padding-h-regular
        public static let componentButtonPaddingHRegular: CGFloat = 20
        /// brand.component.button.padding-h-large
        public static let componentButtonPaddingHLarge: CGFloat = 24
        /// brand.action.light-15
        public static let actionLight15 = EqualTokens.color(0x007A2C, 0.15, dark: 0x007A2C, 0.15)
        /// brand.action.dark-15
        public static let actionDark15 = EqualTokens.color(0x1FD661, 0.15, dark: 0x1FD661, 0.15)
        /// brand.action.light-12
        public static let actionLight12 = EqualTokens.color(0x007A2C, 0.12, dark: 0x007A2C, 0.12)
        /// brand.action.dark-12
        public static let actionDark12 = EqualTokens.color(0x1FD661, 0.12, dark: 0x1FD661, 0.12)
        /// brand.component.button.tonal-light
        public static let componentButtonTonalLight = EqualTokens.color(0xEBEBEB, 1, dark: 0xEBEBEB, 1)
        /// brand.component.button.tonal-dark
        public static let componentButtonTonalDark = EqualTokens.color(0x333333, 1, dark: 0x333333, 1)
        /// brand.component.button.on-tonal-light
        public static let componentButtonOnTonalLight = EqualTokens.color(0x111111, 1, dark: 0x111111, 1)
        /// brand.component.button.on-tonal-dark
        public static let componentButtonOnTonalDark = EqualTokens.color(0xF7F7F7, 1, dark: 0xF7F7F7, 1)
    }

    public enum Color {
        /// color.bg.primary
        public static let bgPrimary = EqualTokens.color(0xF7F7F7, 1, dark: 0x000000, 1)
        /// color.bg.surface
        public static let bgSurface = EqualTokens.color(0xFFFFFF, 1, dark: 0x1A1A1A, 1)
        /// color.bg.sheet
        public static let bgSheet = EqualTokens.color(0xF7F7F7, 1, dark: 0x1A1A1A, 1)
        /// color.bg.raised
        public static let bgRaised = EqualTokens.color(0xFFFFFF, 1, dark: 0x222222, 1)
        /// color.bg.elevated
        public static let bgElevated = EqualTokens.color(0xFFFFFF, 1, dark: 0x333333, 1)
        /// color.bg.fill
        public static let bgFill = EqualTokens.color(0xEBEBEB, 1, dark: 0x333333, 1)
        /// color.bg.split
        public static let bgSplit = EqualTokens.color(0xDDDDDD, 1, dark: 0x333333, 1)
        /// color.bg.nav-bottom
        public static let bgNavBottom = EqualTokens.color(0xFFFFFF, 0.16, dark: 0xFFFFFF, 0.08)
        /// color.bg.overlay
        public static let bgOverlay = EqualTokens.color(0x1E1E1E, 0.4, dark: 0x545454, 0.4)
        /// color.bg.scrim
        public static let bgScrim = EqualTokens.color(0x1E1E1E, 0.85, dark: 0x1E1E1E, 0.85)
        /// color.bg.glass
        public static let bgGlass = EqualTokens.color(0xFFFFFF, 0.8, dark: 0x1A1A1A, 0.8)
        /// color.bg.glass-soft
        public static let bgGlassSoft = EqualTokens.color(0xFFFFFF, 0.6, dark: 0x1A1A1A, 0.6)
        /// color.text.primary
        public static let textPrimary = EqualTokens.color(0x111111, 1, dark: 0xF7F7F7, 1)
        /// color.text.secondary
        public static let textSecondary = EqualTokens.color(0x555555, 1, dark: 0xBBBBBB, 1)
        /// color.text.placeholder
        public static let textPlaceholder = EqualTokens.color(0x717171, 1, dark: 0x9B9B9B, 1)
        /// color.text.action
        public static let textAction = EqualTokens.color(0x007A2C, 1, dark: 0x1FD661, 1)
        /// color.text.action-disabled
        public static let textActionDisabled = EqualTokens.color(0xCCCCCC, 1, dark: 0x444444, 1)
        /// color.text.on-action
        public static let textOnAction = EqualTokens.color(0xFFFFFF, 1, dark: 0x000000, 1)
        /// color.text.on-action-disabled
        public static let textOnActionDisabled = EqualTokens.color(0x888888, 1, dark: 0x888888, 1)
        /// color.text.on-action-secondary
        public static let textOnActionSecondary = EqualTokens.color(0xFFFFFF, 0.8, dark: 0x000000, 0.6)
        /// color.text.on-danger
        public static let textOnDanger = EqualTokens.color(0xFFFFFF, 1, dark: 0x000000, 1)
        /// color.text.on-secondary
        public static let textOnSecondary = EqualTokens.color(0x000000, 1, dark: 0x000000, 1)
        /// color.text.on-overlay
        public static let textOnOverlay = EqualTokens.color(0xFFFFFF, 1, dark: 0xFFFFFF, 1)
        /// color.text.action-on-dark
        public static let textActionOnDark = EqualTokens.color(0x1FD661, 1, dark: 0x1FD661, 1)
        /// color.button.primary
        public static let buttonPrimary = EqualTokens.color(0x007A2C, 1, dark: 0x1FD661, 1)
        /// color.button.secondary
        public static let buttonSecondary = EqualTokens.color(0xBAFF29, 1, dark: 0x00B140, 1)
        /// color.button.danger
        public static let buttonDanger = EqualTokens.color(0xC50000, 1, dark: 0xFF6666, 1)
        /// color.button.disabled
        public static let buttonDisabled = EqualTokens.color(0xDDDDDD, 1, dark: 0x444444, 1)
        /// color.button.primary-on-dark
        public static let buttonPrimaryOnDark = EqualTokens.color(0x007A2C, 1, dark: 0x007A2C, 1)
        /// color.stroke.subtle
        public static let strokeSubtle = EqualTokens.color(0x000000, 0.05, dark: 0xFFFFFF, 0.08)
        /// color.stroke.medium
        public static let strokeMedium = EqualTokens.color(0x000000, 0.08, dark: 0xFFFFFF, 0.16)
        /// color.stroke.strong
        public static let strokeStrong = EqualTokens.color(0x000000, 0.32, dark: 0xFFFFFF, 0.32)
        /// color.fill.subtle
        public static let fillSubtle = EqualTokens.color(0x000000, 0.05, dark: 0xFFFFFF, 0.08)
        /// color.fill.medium
        public static let fillMedium = EqualTokens.color(0x000000, 0.08, dark: 0xFFFFFF, 0.16)
        /// color.fill.strong
        public static let fillStrong = EqualTokens.color(0x000000, 0.43, dark: 0xFFFFFF, 0.34)
        /// color.fill.brand-subtle
        public static let fillBrandSubtle = EqualTokens.color(0x007A2C, 0.08, dark: 0x1FD661, 0.08)
        /// color.fill.brand-medium
        public static let fillBrandMedium = EqualTokens.color(0x007A2C, 0.16, dark: 0x1FD661, 0.16)
        /// color.fill.brand-tint
        public static let fillBrandTint = EqualTokens.color(0xE9FFEA, 1, dark: 0x1E3A24, 1)
        /// color.fill.control
        public static let fillControl = EqualTokens.color(0xF5F5F5, 1, dark: 0xFFFFFF, 0.16)
        /// color.fill.danger-subtle
        public static let fillDangerSubtle = EqualTokens.color(0xC50000, 0.08, dark: 0xFF6666, 0.16)
        /// color.feedback.error
        public static let feedbackError = EqualTokens.color(0xC50000, 1, dark: 0xFF6A6A, 1)
        /// color.feedback.warning
        public static let feedbackWarning = EqualTokens.color(0xE06500, 1, dark: 0xFF9F29, 1)
        /// color.feedback.success
        public static let feedbackSuccess = EqualTokens.color(0x007A2C, 1, dark: 0x1FD661, 1)
        /// color.action.stroke.unread
        public static let actionStrokeUnread = EqualTokens.color(0x007A2C, 0.36, dark: 0x1FD661, 0.36)
        /// color.action.fill.unread
        public static let actionFillUnread = EqualTokens.color(0x007A2C, 0.08, dark: 0x1FD661, 0.08)
        /// color.action.bottom
        public static let actionBottom = EqualTokens.color(0xEBEBEB, 1, dark: 0x191919, 1)
        /// color.state.chat-pressed
        public static let stateChatPressed = EqualTokens.color(0x000000, 0.03, dark: 0xFFFFFF, 0.08)
        /// color.brand.green
        public static let brandGreen = EqualTokens.color(0x00B140, 1, dark: 0x00B140, 1)
        /// color.brand.lime
        public static let brandLime = EqualTokens.color(0xBAFF29, 1, dark: 0xBAFF29, 1)
        /// color.brand.green-bright
        public static let brandGreenBright = EqualTokens.color(0x1FD661, 1, dark: 0x1FD661, 1)
        /// color.brand.white
        public static let brandWhite = EqualTokens.color(0xFFFFFF, 1, dark: 0xFFFFFF, 1)
        /// color.brand.black
        public static let brandBlack = EqualTokens.color(0x000000, 1, dark: 0x000000, 1)
        /// color.component.glass-button.default
        public static let componentGlassButtonDefault = EqualTokens.color(0xFFFFFF, 0.3, dark: 0xFFFFFF, 0.02)
        /// color.component.glass-button.destructive
        public static let componentGlassButtonDestructive = EqualTokens.color(0xB60000, 0.02, dark: 0xB60000, 0.04)
        /// color.component.chat-bubble.user-bg
        public static let componentChatBubbleUserBg = EqualTokens.color(0xE8FFED, 1, dark: 0x1E2C22, 1)
        /// color.component.chat-bubble.user-title
        public static let componentChatBubbleUserTitle = EqualTokens.color(0x006223, 1, dark: 0xBBFF9C, 1)
        /// color.component.chat-bubble.user-bg-own
        public static let componentChatBubbleUserBgOwn = EqualTokens.color(0xF5EBDA, 1, dark: 0x3A3020, 1)
        /// color.component.chat-bubble.other-bg
        public static let componentChatBubbleOtherBg = EqualTokens.color(0xFFFFFF, 1, dark: 0x222222, 1)
        /// color.component.chat-bubble.user-tile
        public static let componentChatBubbleUserTile = EqualTokens.color(0xFFFFFF, 0.6, dark: 0xFFFFFF, 0.08)
        /// color.component.action-card.highlight
        public static let componentActionCardHighlight = EqualTokens.color(0xDCFFE4, 1, dark: 0x233428, 1)
        /// color.component.toast.background
        public static let componentToastBackground = EqualTokens.color(0x2C2C2C, 1, dark: 0x3C3C3C, 1)
        /// color.component.toast.content
        public static let componentToastContent = EqualTokens.color(0xFFFFFF, 1, dark: 0xFFFFFF, 1)
        /// color.component.toggle.track
        public static let componentToggleTrack = EqualTokens.color(0xE0E0E0, 1, dark: 0x444444, 1)
        /// color.component.toggle.thumb-off
        public static let componentToggleThumbOff = EqualTokens.color(0xFFFFFF, 1, dark: 0x6E6E6E, 1)
        /// color.component.toggle.glyph-on
        public static let componentToggleGlyphOn = EqualTokens.color(0x1C1B1F, 1, dark: 0x1C1B1F, 1)
        /// color.component.toggle.glyph-off
        public static let componentToggleGlyphOff = EqualTokens.color(0x9E9E9E, 1, dark: 0x1C1B1F, 1)
        /// color.component.selection.edge
        public static let componentSelectionEdge = EqualTokens.color(0x949494, 1, dark: 0x666666, 1)
        /// color.component.field.edge
        public static let componentFieldEdge = EqualTokens.color(0x949494, 1, dark: 0x666666, 1)
        /// color.component.skeleton.fill
        public static let componentSkeletonFill = EqualTokens.color(0xE6E6E6, 1, dark: 0x323232, 1)
        /// color.component.suggestion-pill.fill
        public static let componentSuggestionPillFill = EqualTokens.color(0xE1EFE5, 1, dark: 0x16261C, 1)
        /// color.component.suggestion-pill.label
        public static let componentSuggestionPillLabel = EqualTokens.color(0x007A2C, 1, dark: 0x86D4A4, 1)
        /// color.component.media.content
        public static let componentMediaContent = EqualTokens.color(0xFFFFFF, 1, dark: 0xFFFFFF, 1)
        /// color.component.media.ground
        public static let componentMediaGround = EqualTokens.color(0x000000, 1, dark: 0x000000, 1)
        /// color.component.call.ground-top
        public static let componentCallGroundTop = EqualTokens.color(0x2B3A4A, 1, dark: 0x2B3A4A, 1)
        /// color.component.call.ground-bottom
        public static let componentCallGroundBottom = EqualTokens.color(0x0E1318, 1, dark: 0x0E1318, 1)
        /// color.component.call.tile
        public static let componentCallTile = EqualTokens.color(0x3D4F5F, 1, dark: 0x3D4F5F, 1)
        /// color.component.call.equal-ground-top
        public static let componentCallEqualGroundTop = EqualTokens.color(0x0E2A1C, 1, dark: 0x0E2A1C, 1)
        /// color.component.call.equal-ground-bottom
        public static let componentCallEqualGroundBottom = EqualTokens.color(0x050B09, 1, dark: 0x050B09, 1)
        /// color.component.attach.blue
        public static let componentAttachBlue = EqualTokens.color(0x4F8BF0, 1, dark: 0x4F8BF0, 1)
        /// color.component.attach.green
        public static let componentAttachGreen = EqualTokens.color(0x3DBE8B, 1, dark: 0x3DBE8B, 1)
        /// color.component.attach.yellow
        public static let componentAttachYellow = EqualTokens.color(0xF2B33D, 1, dark: 0xF2B33D, 1)
        /// color.component.attach.red
        public static let componentAttachRed = EqualTokens.color(0xE5484D, 1, dark: 0xE5484D, 1)
        /// color.component.attach.teal
        public static let componentAttachTeal = EqualTokens.color(0x3DB7A6, 1, dark: 0x3DB7A6, 1)
        /// color.component.ai-gradient.violet
        public static let componentAiGradientViolet = EqualTokens.color(0x7C5CFF, 1, dark: 0xA996FF, 1)
        /// color.component.ai-gradient.blue
        public static let componentAiGradientBlue = EqualTokens.color(0x3B82F6, 1, dark: 0x7FB2FF, 1)
        /// color.component.ai-gradient.teal
        public static let componentAiGradientTeal = EqualTokens.color(0x0EA5A4, 1, dark: 0x4FD1C5, 1)
        /// color.component.plan-card.tint
        public static let componentPlanCardTint = EqualTokens.color(0xFFF3D1, 1, dark: 0x2E2610, 1)
        /// color.component.plan-card.gold
        public static let componentPlanCardGold = EqualTokens.color(0xFFD040, 1, dark: 0xFFD040, 1)
        /// color.component.plan-card.gold-text
        public static let componentPlanCardGoldText = EqualTokens.color(0x8A5A00, 1, dark: 0xFFD040, 1)
        /// color.component.plan-card.edge
        public static let componentPlanCardEdge = EqualTokens.color(0xFFD040, 0.4, dark: 0xFFD040, 0.2)
        /// color.component.plan-card.gold-deep
        public static let componentPlanCardGoldDeep = EqualTokens.color(0xC9972B, 1, dark: 0xC9972B, 1)
        /// color.component.plan-card.gold-pale
        public static let componentPlanCardGoldPale = EqualTokens.color(0xFFF1C2, 1, dark: 0xFFF1C2, 1)
        /// color.component.plan-card.sheen
        public static let componentPlanCardSheen = EqualTokens.color(0xFFFFFF, 0.8, dark: 0xFFFFFF, 0.08)
        /// color.component.ambient.wash
        public static let componentAmbientWash = EqualTokens.color(0x00B140, 0.02, dark: 0x1FD661, 0.02)
        /// color.component.ambient.glow
        public static let componentAmbientGlow = EqualTokens.color(0x00B140, 0.08, dark: 0x1FD661, 0.08)
        /// color.component.ambient.glow-cool
        public static let componentAmbientGlowCool = EqualTokens.color(0x0EA5A4, 0.04, dark: 0x4FD1C5, 0.04)
        /// color.component.weather.sky-day
        public static let componentWeatherSkyDay = EqualTokens.color(0xBFE1FF, 0.4, dark: 0x2F6FB5, 0.16)
        /// color.component.weather.sky-golden
        public static let componentWeatherSkyGolden = EqualTokens.color(0xFFE2B0, 0.4, dark: 0xB8742A, 0.16)
        /// color.component.weather.sky-overcast
        public static let componentWeatherSkyOvercast = EqualTokens.color(0xD5DEE8, 0.4, dark: 0x4A5564, 0.2)
        /// color.component.weather.sky-rain
        public static let componentWeatherSkyRain = EqualTokens.color(0xBCC8D6, 0.4, dark: 0x35414F, 0.3)
        /// color.component.weather.sky-night
        public static let componentWeatherSkyNight = EqualTokens.color(0xC9CCF7, 0.3, dark: 0x2A2F6B, 0.3)
        /// color.component.weather.sun
        public static let componentWeatherSun = EqualTokens.color(0xFFD45C, 1, dark: 0xFFD98A, 1)
        /// color.component.weather.sun-golden
        public static let componentWeatherSunGolden = EqualTokens.color(0xFFB54A, 1, dark: 0xFFB866, 1)
        /// color.component.weather.moon
        public static let componentWeatherMoon = EqualTokens.color(0xF2EFD8, 1, dark: 0xF2EFD8, 1)
        /// color.component.weather.cloud
        public static let componentWeatherCloud = EqualTokens.color(0xFFFFFF, 0.8, dark: 0xFFFFFF, 0.08)
        /// color.component.weather.cloud-rain
        public static let componentWeatherCloudRain = EqualTokens.color(0x93A1B2, 0.3, dark: 0x8090A3, 0.16)
        /// color.component.weather.rain
        public static let componentWeatherRain = EqualTokens.color(0x5F7389, 0.3, dark: 0xB5C4D4, 0.2)
        /// color.component.weather.star
        public static let componentWeatherStar = EqualTokens.color(0x6E76C4, 0.4, dark: 0xFFFFFF, 0.6)
        /// color.component.noticed-card.bloom-cyan
        public static let componentNoticedCardBloomCyan = EqualTokens.color(0x96EFFF, 1, dark: 0x96EFFF, 1)
        /// color.component.noticed-card.bloom-indigo
        public static let componentNoticedCardBloomIndigo = EqualTokens.color(0x2900B1, 1, dark: 0x2900B1, 1)
        /// color.component.noticed-card.bloom-sky
        public static let componentNoticedCardBloomSky = EqualTokens.color(0x0076B1, 1, dark: 0x0076B1, 1)
        /// color.component.noticed-card.bloom-pink
        public static let componentNoticedCardBloomPink = EqualTokens.color(0xFF5E9C, 1, dark: 0xFF5E9C, 1)
        /// color.component.noticed-card.bloom-red
        public static let componentNoticedCardBloomRed = EqualTokens.color(0xB10000, 1, dark: 0xB10000, 1)
        /// color.component.noticed-card.bloom-purple
        public static let componentNoticedCardBloomPurple = EqualTokens.color(0x9600B1, 1, dark: 0x9600B1, 1)
        /// color.component.avatar-tone.green.ground
        public static let componentAvatarToneGreenGround = EqualTokens.color(0xDDF0E3, 1, dark: 0x1F5A36, 1)
        /// color.component.avatar-tone.green.ink
        public static let componentAvatarToneGreenInk = EqualTokens.color(0x1F7945, 1, dark: 0xBDEDCD, 1)
        /// color.component.avatar-tone.blue.ground
        public static let componentAvatarToneBlueGround = EqualTokens.color(0xDCE8F6, 1, dark: 0x234B78, 1)
        /// color.component.avatar-tone.blue.ink
        public static let componentAvatarToneBlueInk = EqualTokens.color(0x2A5F9E, 1, dark: 0xC3DAF6, 1)
        /// color.component.avatar-tone.purple.ground
        public static let componentAvatarTonePurpleGround = EqualTokens.color(0xE8E1F5, 1, dark: 0x46387C, 1)
        /// color.component.avatar-tone.purple.ink
        public static let componentAvatarTonePurpleInk = EqualTokens.color(0x5E46A0, 1, dark: 0xDAD0F6, 1)
        /// color.component.avatar-tone.orange.ground
        public static let componentAvatarToneOrangeGround = EqualTokens.color(0xF7E6D8, 1, dark: 0x70451F, 1)
        /// color.component.avatar-tone.orange.ink
        public static let componentAvatarToneOrangeInk = EqualTokens.color(0xA1551C, 1, dark: 0xF8D6B6, 1)
        /// color.component.avatar-tone.teal.ground
        public static let componentAvatarToneTealGround = EqualTokens.color(0xDAEFEE, 1, dark: 0x1C5856, 1)
        /// color.component.avatar-tone.teal.ink
        public static let componentAvatarToneTealInk = EqualTokens.color(0x1E7472, 1, dark: 0xB7EAE7, 1)
        /// color.component.avatar-tone.pink.ground
        public static let componentAvatarTonePinkGround = EqualTokens.color(0xF5E0E5, 1, dark: 0x6C2C40, 1)
        /// color.component.avatar-tone.pink.ink
        public static let componentAvatarTonePinkInk = EqualTokens.color(0x9E3A55, 1, dark: 0xF6C7D3, 1)
        /// color.component.badge.action-fill
        public static let componentBadgeActionFill = EqualTokens.color(0x007A2C, 1, dark: 0x1FD661, 0.16)
        /// color.component.badge.action-label
        public static let componentBadgeActionLabel = EqualTokens.color(0xFFFFFF, 1, dark: 0x1FD661, 1)
        /// color.text.muted
        public static let textMuted = EqualTokens.color(0x5E5E5E, 1, dark: 0xD1D3D9, 1)
        /// color.button.primary-tint
        public static let buttonPrimaryTint = EqualTokens.color(0x007A2C, 0.15, dark: 0x1FD661, 0.15)
        /// color.component.media.scrim
        public static let componentMediaScrim = EqualTokens.color(0x000000, 0.45, dark: 0x000000, 0.45)
        /// color.component.message-card.tile
        public static let componentMessageCardTile = EqualTokens.color(0x111111, 0.04, dark: 0xF7F7F7, 0.04)
        /// color.stroke.error-muted
        public static let strokeErrorMuted = EqualTokens.color(0xC50000, 0.6, dark: 0xFF6666, 0.6)
        /// color.component.toast.error
        public static let componentToastError = EqualTokens.color(0xC50000, 1, dark: 0xC50000, 1)
        /// color.component.sheet.opaque
        public static let componentSheetOpaque = EqualTokens.color(0xF7F7F7, 1, dark: 0x1A1A1A, 1)
        /// color.component.sheet.plain
        public static let componentSheetPlain = EqualTokens.color(0xF7F7F7, 1, dark: 0x1A1A1A, 1)
        /// color.component.sheet-action.secondary
        public static let componentSheetActionSecondary = EqualTokens.color(0xFFFFFF, 1, dark: 0x000000, 1)
        /// color.component.sheet-action.destructive
        public static let componentSheetActionDestructive = EqualTokens.color(0xC50000, 1, dark: 0xC50000, 1)
        /// color.component.sheet-action.on-destructive
        public static let componentSheetActionOnDestructive = EqualTokens.color(0xFFFFFF, 1, dark: 0xFFFFFF, 1)
        /// color.component.sheet-action.outlined-tint
        public static let componentSheetActionOutlinedTint = EqualTokens.color(0x007A2C, 0.12, dark: 0x1FD661, 0.12)
        /// color.component.sheet-action.danger
        public static let componentSheetActionDanger = EqualTokens.color(0xFF0000, 1, dark: 0xFF0000, 1)
        /// color.component.sheet-action.danger-tint
        public static let componentSheetActionDangerTint = EqualTokens.color(0xFF0000, 0.12, dark: 0xFF0000, 0.12)
        /// color.component.timeline.surface
        public static let componentTimelineSurface = EqualTokens.color(0xFAFAFA, 1, dark: 0x141414, 1)
        /// color.component.timeline.bubble-own
        public static let componentTimelineBubbleOwn = EqualTokens.color(0xEFFFF5, 1, dark: 0x3F4946, 1)
        /// color.component.timeline.bubble-other
        public static let componentTimelineBubbleOther = EqualTokens.color(0xFFFFFF, 1, dark: 0x1E1E1E, 1)
        /// color.component.timeline.sender-assistant
        public static let componentTimelineSenderAssistant = EqualTokens.color(0x00B140, 1, dark: 0xBAFF29, 1)
        /// color.component.timeline.sender-user
        public static let componentTimelineSenderUser = EqualTokens.color(0x006223, 1, dark: 0xBBFF9C, 1)
        /// color.component.timeline.sender-caller
        public static let componentTimelineSenderCaller = EqualTokens.color(0xB26209, 1, dark: 0xE9A23B, 1)
        /// color.component.timeline.message
        public static let componentTimelineMessage = EqualTokens.color(0x000000, 1, dark: 0xFFFFFF, 1)
        /// color.component.timeline.timestamp
        public static let componentTimelineTimestamp = EqualTokens.color(0x737373, 1, dark: 0x9E9E9E, 1)
        /// color.component.timeline.detail
        public static let componentTimelineDetail = EqualTokens.color(0x242424, 1, dark: 0xF2F2F2, 1)
        /// color.component.timeline.detail-secondary
        public static let componentTimelineDetailSecondary = EqualTokens.color(0x6B6B6B, 1, dark: 0xB0B0B0, 1)
        /// color.component.timeline.date-pill
        public static let componentTimelineDatePill = EqualTokens.color(0xFFFFFF, 0.92, dark: 0x2A2929, 0.92)
        /// color.component.timeline.pill
        public static let componentTimelinePill = EqualTokens.color(0xFFFFFF, 1, dark: 0x2A2929, 1)
        /// color.component.timeline.pill-text
        public static let componentTimelinePillText = EqualTokens.color(0x3C3C3C, 1, dark: 0xE6E6E6, 1)
        /// color.component.timeline.tag-border
        public static let componentTimelineTagBorder = EqualTokens.color(0xDDDDDD, 1, dark: 0x4A4A4A, 1)
        /// color.component.timeline.notice
        public static let componentTimelineNotice = EqualTokens.color(0xEFFFF5, 1, dark: 0x243A24, 1)
        /// color.component.timeline.notice-text
        public static let componentTimelineNoticeText = EqualTokens.color(0x5A6B5F, 1, dark: 0xC7D6CB, 1)
        /// color.component.timeline.card
        public static let componentTimelineCard = EqualTokens.color(0xF7F7F7, 1, dark: 0x2A2929, 1)
        /// color.component.timeline.icon-well
        public static let componentTimelineIconWell = EqualTokens.color(0xFFFFFF, 1, dark: 0x1E1E1E, 1)
        /// color.component.timeline.divider
        public static let componentTimelineDivider = EqualTokens.color(0xEDEDED, 1, dark: 0x3A3A3A, 1)
        /// color.component.timeline.action
        public static let componentTimelineAction = EqualTokens.color(0x00B140, 1, dark: 0xBAFF29, 1)
        /// color.component.timeline.action-disabled
        public static let componentTimelineActionDisabled = EqualTokens.color(0x9E9E9E, 1, dark: 0x6E6E6E, 1)
        /// color.component.timeline.waveform-track
        public static let componentTimelineWaveformTrack = EqualTokens.color(0xB9C4BD, 1, dark: 0x6E7A72, 1)
        /// color.component.timeline.audio-surface
        public static let componentTimelineAudioSurface = EqualTokens.color(0xF2F2F2, 1, dark: 0x3C3C3C, 1)
        /// color.component.timeline.icon-missed
        public static let componentTimelineIconMissed = EqualTokens.color(0xC50000, 1, dark: 0xEB1C23, 1)
        /// color.component.timeline.icon-muted
        public static let componentTimelineIconMuted = EqualTokens.color(0xFF9800, 1, dark: 0xFFB74D, 1)
        /// color.component.timeline.well-muted
        public static let componentTimelineWellMuted = EqualTokens.color(0xFFF3E0, 1, dark: 0x1E1E1E, 1)
        /// color.component.timeline.well-patched
        public static let componentTimelineWellPatched = EqualTokens.color(0xE4FFEE, 1, dark: 0x1E1E1E, 1)
        /// color.component.timeline.star-off
        public static let componentTimelineStarOff = EqualTokens.color(0xDFDFDF, 1, dark: 0x3C3C3C, 1)
        /// color.component.timeline.thumb
        public static let componentTimelineThumb = EqualTokens.color(0xFFFFFF, 1, dark: 0x222222, 1)
        /// color.component.timeline.thumb-ring
        public static let componentTimelineThumbRing = EqualTokens.color(0x000000, 0.05, dark: 0xFFFFFF, 0.08)
        /// color.component.timeline.thumb-ink
        public static let componentTimelineThumbInk = EqualTokens.color(0x555555, 1, dark: 0xBBBBBB, 1)
        /// color.component.timeline.thumb-ink-selected
        public static let componentTimelineThumbInkSelected = EqualTokens.color(0x111111, 1, dark: 0xF7F7F7, 1)
        /// color.component.timeline.action-card
        public static let componentTimelineActionCard = EqualTokens.color(0xFFFFFF, 1, dark: 0x222222, 1)
        /// color.component.timeline.action-card-box
        public static let componentTimelineActionCardBox = EqualTokens.color(0xF7F7F7, 1, dark: 0x000000, 1)
        /// color.component.timeline.action-card-title
        public static let componentTimelineActionCardTitle = EqualTokens.color(0x111111, 1, dark: 0xF7F7F7, 1)
        /// color.component.timeline.action-card-detail
        public static let componentTimelineActionCardDetail = EqualTokens.color(0x555555, 1, dark: 0xBBBBBB, 1)
        /// color.component.timeline.disclaimer
        public static let componentTimelineDisclaimer = EqualTokens.color(0xF0FFF4, 1, dark: 0x1A2F1A, 1)
        /// color.component.timeline.disclaimer-text
        public static let componentTimelineDisclaimerText = EqualTokens.color(0x6B6B6B, 1, dark: 0xA0A0A0, 1)
        /// color.component.timeline.disclaimer-rule
        public static let componentTimelineDisclaimerRule = EqualTokens.color(0xE0E0E0, 1, dark: 0x333333, 1)
        /// color.component.timeline.avatar-ground
        public static let componentTimelineAvatarGround = EqualTokens.color(0x8E8E93, 0.15, dark: 0x8E8E93, 0.15)
        /// color.component.timeline.mark-dot
        public static let componentTimelineMarkDot = EqualTokens.color(0xFFFFFF, 1, dark: 0x222222, 1)
        /// color.component.chat-bubble.user-fill
        public static let componentChatBubbleUserFill = EqualTokens.color(0x000000, 0.08, dark: 0xFFFFFF, 0.2)
        /// color.component.answer.yes-fill
        public static let componentAnswerYesFill = EqualTokens.color(0x007A2C, 1, dark: 0x1FD661, 1)
        /// color.component.answer.yes-text
        public static let componentAnswerYesText = EqualTokens.color(0xFFFFFF, 1, dark: 0x000000, 1)
        /// color.component.answer.other-fill
        public static let componentAnswerOtherFill = EqualTokens.color(0x111111, 1, dark: 0xF7F7F7, 1)
        /// color.component.answer.other-text
        public static let componentAnswerOtherText = EqualTokens.color(0xFFFFFF, 1, dark: 0x1A1A1A, 1)
        /// color.component.orb-onboarding.orb-lit
        public static let componentOrbOnboardingOrbLit = EqualTokens.color(0x00B140, 1, dark: 0x1FD661, 1)
        /// color.component.orb-onboarding.orb-deep
        public static let componentOrbOnboardingOrbDeep = EqualTokens.color(0x007A2C, 1, dark: 0x00B140, 1)
        /// color.bg.inverse
        public static let bgInverse = EqualTokens.color(0x111111, 1, dark: 0xF7F7F7, 1)
        /// color.text.on-inverse
        public static let textOnInverse = EqualTokens.color(0xFFFFFF, 1, dark: 0x1A1A1A, 1)
        /// color.component.button.tonal
        public static let componentButtonTonal = EqualTokens.color(0xEBEBEB, 1, dark: 0x333333, 1)
        /// color.component.button.on-tonal
        public static let componentButtonOnTonal = EqualTokens.color(0x111111, 1, dark: 0xF7F7F7, 1)
        /// color.component.intro-card.lilac-top
        public static let componentIntroCardLilacTop = EqualTokens.color(0xF4F0FF, 1, dark: 0x2C2644, 1)
        /// color.component.intro-card.lilac-bottom
        public static let componentIntroCardLilacBottom = EqualTokens.color(0xDAD0F6, 1, dark: 0x1D1930, 1)
        /// color.component.intro-card.lilac-edge
        public static let componentIntroCardLilacEdge = EqualTokens.color(0x7C5CFF, 1, dark: 0xA996FF, 1)
        /// color.component.intro-card.lilac-glow
        public static let componentIntroCardLilacGlow = EqualTokens.color(0xFFC9EA, 0.85, dark: 0x7A3A8A, 0.55)
        /// color.component.intro-card.sky-top
        public static let componentIntroCardSkyTop = EqualTokens.color(0xEDF7FF, 1, dark: 0x1D2D3D, 1)
        /// color.component.intro-card.sky-bottom
        public static let componentIntroCardSkyBottom = EqualTokens.color(0xCDE6FB, 1, dark: 0x14202C, 1)
        /// color.component.intro-card.sky-glow
        public static let componentIntroCardSkyGlow = EqualTokens.color(0xBDEDCD, 0.8, dark: 0x3DBE8B, 0.3)
        /// color.component.intro-card.blush-top
        public static let componentIntroCardBlushTop = EqualTokens.color(0xFFF0F5, 1, dark: 0x3B2331, 1)
        /// color.component.intro-card.blush-bottom
        public static let componentIntroCardBlushBottom = EqualTokens.color(0xFAD6E4, 1, dark: 0x2B1924, 1)
        /// color.component.intro-card.blush-glow
        public static let componentIntroCardBlushGlow = EqualTokens.color(0xF8D6B6, 1, dark: 0xA1551C, 0.4)
        /// color.component.intro-card.bloom
        public static let componentIntroCardBloom = EqualTokens.color(0xFFFFFF, 0.8, dark: 0xFFFFFF, 0.08)
        /// color.component.intro-card.ripple
        public static let componentIntroCardRipple = EqualTokens.color(0xFFFFFF, 0.8, dark: 0xFFFFFF, 0.16)
        /// color.component.intro-card.grain-light
        public static let componentIntroCardGrainLight = EqualTokens.color(0xFFFFFF, 0.6, dark: 0xFFFFFF, 0.08)
        /// color.component.intro-card.grain-dark
        public static let componentIntroCardGrainDark = EqualTokens.color(0x000000, 0.08, dark: 0x000000, 0.2)
        /// color.component.intro-card.scrim
        public static let componentIntroCardScrim = EqualTokens.color(0x000000, 0.6, dark: 0x000000, 0.6)
        /// color.component.call-stage.top
        public static let componentCallStageTop = EqualTokens.color(0xEFFFF5, 1, dark: 0x12512A, 1)
        /// color.component.call-stage.bottom
        public static let componentCallStageBottom = EqualTokens.color(0xFFFFFF, 1, dark: 0x041A0C, 1)
        /// color.component.call-stage.bloom-a
        public static let componentCallStageBloomA = EqualTokens.color(0xBDEDCD, 1, dark: 0x1FD661, 0.36)
        /// color.component.call-stage.bloom-b
        public static let componentCallStageBloomB = EqualTokens.color(0xEAF9B6, 0.901961, dark: 0xBAFF29, 0.12)
        /// color.component.call-stage.bloom-c
        public static let componentCallStageBloomC = EqualTokens.color(0xBFE1FF, 0.4, dark: 0x1F7945, 0.4)
        /// color.component.call-stage.panel
        public static let componentCallStagePanel = EqualTokens.color(0xFFFFFF, 0.6, dark: 0xFFFFFF, 0.08)
        /// color.component.call-stage.panel-edge
        public static let componentCallStagePanelEdge = EqualTokens.color(0xFFFFFF, 0.8, dark: 0xFFFFFF, 0.16)
        /// color.component.green-card.ground-top
        public static let componentGreenCardGroundTop = EqualTokens.color(0x17181B, 1, dark: 0x17181B, 1)
        /// color.component.green-card.ground-middle
        public static let componentGreenCardGroundMiddle = EqualTokens.color(0x08090A, 1, dark: 0x08090A, 1)
        /// color.component.green-card.ground-bottom
        public static let componentGreenCardGroundBottom = EqualTokens.color(0x020203, 1, dark: 0x020203, 1)
        /// color.component.green-card.sheen-start
        public static let componentGreenCardSheenStart = EqualTokens.color(0xFFFFFF, 0.129412, dark: 0xFFFFFF, 0.129412)
        /// color.component.green-card.sheen-end
        public static let componentGreenCardSheenEnd = EqualTokens.color(0xFFFFFF, 0.05098, dark: 0xFFFFFF, 0.05098)
        /// color.component.green-card.edge-bright
        public static let componentGreenCardEdgeBright = EqualTokens.color(0xFFFFFF, 0.6, dark: 0xFFFFFF, 0.6)
        /// color.component.green-card.edge
        public static let componentGreenCardEdge = EqualTokens.color(0xFFFFFF, 0.08, dark: 0xFFFFFF, 0.08)
        /// color.component.green-card.edge-soft
        public static let componentGreenCardEdgeSoft = EqualTokens.color(0xFFFFFF, 0.05098, dark: 0xFFFFFF, 0.05098)
        /// color.component.green-card.edge-end
        public static let componentGreenCardEdgeEnd = EqualTokens.color(0xFFFFFF, 0.3, dark: 0xFFFFFF, 0.3)
        /// color.component.green-card.key-top
        public static let componentGreenCardKeyTop = EqualTokens.color(0x2B2D32, 1, dark: 0x2B2D32, 1)
        /// color.component.green-card.key-bottom
        public static let componentGreenCardKeyBottom = EqualTokens.color(0x1B1C20, 1, dark: 0x1B1C20, 1)
        /// color.component.green-card.key-edge-top
        public static let componentGreenCardKeyEdgeTop = EqualTokens.color(0xFFFFFF, 0.2, dark: 0xFFFFFF, 0.2)
        /// color.component.green-card.send-top
        public static let componentGreenCardSendTop = EqualTokens.color(0x484B52, 1, dark: 0x484B52, 1)
        /// color.component.green-card.send-bottom
        public static let componentGreenCardSendBottom = EqualTokens.color(0x303237, 1, dark: 0x303237, 1)
        /// color.component.green-card.shine
        public static let componentGreenCardShine = EqualTokens.color(0xFFFFFF, 0.32, dark: 0xFFFFFF, 0.32)
        /// color.component.green-card.listening
        public static let componentGreenCardListening = EqualTokens.color(0xBAFF29, 0.219608, dark: 0xBAFF29, 0.219608)
        /// color.component.green-card.listening-edge
        public static let componentGreenCardListeningEdge = EqualTokens.color(0xBAFF29, 0.6, dark: 0xBAFF29, 0.6)
    }

    public enum Elevation {
        /// elevation.level1
        public static let level1: [Shadow] = [Shadow(color: EqualTokens.color(0x000000, 0.08, dark: 0x000000, 0.08), x: 0, y: 2, blur: 8, spread: 0, inset: false)]
        /// elevation.level2
        public static let level2: [Shadow] = [Shadow(color: EqualTokens.color(0x000000, 0.16, dark: 0x000000, 0.16), x: 0, y: 4, blur: 16, spread: 0, inset: false)]
        /// elevation.level3
        public static let level3: [Shadow] = [Shadow(color: EqualTokens.color(0x000000, 0.2, dark: 0x000000, 0.2), x: 0, y: 8, blur: 32, spread: 0, inset: false)]
        /// elevation.headline
        public static let headline: [Shadow] = [Shadow(color: EqualTokens.color(0x000000, 0.2, dark: 0x000000, 0.2), x: 0, y: 15, blur: 76, spread: 0, inset: false)]
        /// elevation.title
        public static let title: [Shadow] = [Shadow(color: EqualTokens.color(0x000000, 0.2, dark: 0x000000, 0.2), x: 0, y: 3, blur: 16, spread: 0, inset: false)]
        /// elevation.thumb
        public static let thumb: [Shadow] = [Shadow(color: EqualTokens.color(0x000000, 0.05, dark: 0x000000, 0.05), x: 0, y: 1, blur: 2, spread: 0, inset: false)]
        /// elevation.glow-brand
        public static let glowBrand: [Shadow] = [Shadow(color: EqualTokens.color(0x00B140, 0.3, dark: 0x00B140, 0.3), x: 0, y: 8, blur: 24, spread: 0, inset: false)]
        /// elevation.toast
        public static let toast: [Shadow] = [Shadow(color: EqualTokens.color(0x000000, 0.15, dark: 0x000000, 0.15), x: 0, y: 4, blur: 8, spread: 0, inset: false)]
        /// elevation.chat-pill
        public static let chatPill: [Shadow] = [Shadow(color: EqualTokens.color(0x000000, 0.08, dark: 0x000000, 0.08), x: 0, y: 1, blur: 2, spread: 0, inset: false)]
    }

    public enum Motion {
        /// motion.duration.instant
        public static let durationInstant: TimeInterval = 0.1
        /// motion.duration.fast
        public static let durationFast: TimeInterval = 0.15
        /// motion.duration.quick
        public static let durationQuick: TimeInterval = 0.2
        /// motion.duration.standard
        public static let durationStandard: TimeInterval = 0.25
        /// motion.duration.moderate
        public static let durationModerate: TimeInterval = 0.3
        /// motion.duration.slow
        public static let durationSlow: TimeInterval = 0.4
        /// motion.duration.deliberate
        public static let durationDeliberate: TimeInterval = 0.6
        /// motion.duration.long
        public static let durationLong: TimeInterval = 0.8
        /// motion.duration.loop
        public static let durationLoop: TimeInterval = 1.2
        /// motion.duration.loop-slow
        public static let durationLoopSlow: TimeInterval = 2
        /// motion.spring.default-response
        public static let springDefaultResponse: TimeInterval = 0.4
        /// motion.spring.snappy-response
        public static let springSnappyResponse: TimeInterval = 0.3
        /// motion.spring.bouncy-response
        public static let springBouncyResponse: TimeInterval = 0.5
        /// motion.spring.lively-response
        public static let springLivelyResponse: TimeInterval = 0.35
        /// motion.spring.gentle-response
        public static let springGentleResponse: TimeInterval = 0.55
        /// motion.messages.think
        public static let messagesThink: TimeInterval = 2.4
        /// motion.messages.swirl
        public static let messagesSwirl: TimeInterval = 6
        /// motion.messages.dissolve
        public static let messagesDissolve: TimeInterval = 0.7
        /// motion.messages.burst
        public static let messagesBurst: TimeInterval = 0.45
        /// motion.messages.glow
        public static let messagesGlow: TimeInterval = 0.9
        /// motion.messages.confetti
        public static let messagesConfetti: TimeInterval = 0.9
        /// motion.messages.pop-delay
        public static let messagesPopDelay: TimeInterval = 0.17
    }

    public enum Opacity {
        /// opacity.hidden
        public static let hidden: Double = 0
        /// opacity.hit-target
        public static let hitTarget: Double = 0.01
        /// opacity.faint
        public static let faint: Double = 0.05
        /// opacity.subtle
        public static let subtle: Double = 0.08
        /// opacity.soft
        public static let soft: Double = 0.16
        /// opacity.light
        public static let light: Double = 0.2
        /// opacity.medium
        public static let medium: Double = 0.3
        /// opacity.disabled
        public static let disabled: Double = 0.4
        /// opacity.muted
        public static let muted: Double = 0.6
        /// opacity.pressed
        public static let pressed: Double = 0.8
        /// opacity.full
        public static let full: Double = 1
    }

    public enum Platform {
        /// platform.min-tap-target
        public static let minTapTarget: CGFloat = 44
        /// platform.status-bar.height
        public static let statusBarHeight: CGFloat = 54
        /// platform.top-bar.height
        public static let topBarHeight: CGFloat = 44
        /// platform.tab-bar.height
        public static let tabBarHeight: CGFloat = 49
        /// platform.home-indicator.height
        public static let homeIndicatorHeight: CGFloat = 34
        /// platform.grabber.width
        public static let grabberWidth: CGFloat = 36
        /// platform.grabber.height
        public static let grabberHeight: CGFloat = 5
        /// platform.switch.width
        public static let switchWidth: CGFloat = 51
        /// platform.switch.height
        public static let switchHeight: CGFloat = 31
        /// platform.screen.width
        public static let screenWidth: CGFloat = 393
        /// platform.screen.height
        public static let screenHeight: CGFloat = 852
        /// platform.type.hero.size
        public static let typeHeroSize: CGFloat = 34
        /// platform.type.hero.line-height
        public static let typeHeroLineHeight: CGFloat = 41
        /// platform.type.hero.weight
        public static let typeHeroWeight: SwiftUI.Font.Weight = .bold
        /// platform.type.screenTitle.size
        public static let typeScreenTitleSize: CGFloat = 28
        /// platform.type.screenTitle.line-height
        public static let typeScreenTitleLineHeight: CGFloat = 34
        /// platform.type.screenTitle.weight
        public static let typeScreenTitleWeight: SwiftUI.Font.Weight = .bold
        /// platform.type.appBarTitle.size
        public static let typeAppBarTitleSize: CGFloat = 17
        /// platform.type.appBarTitle.line-height
        public static let typeAppBarTitleLineHeight: CGFloat = 22
        /// platform.type.appBarTitle.weight
        public static let typeAppBarTitleWeight: SwiftUI.Font.Weight = .semibold
        /// platform.type.sheetTitle.size
        public static let typeSheetTitleSize: CGFloat = 22
        /// platform.type.sheetTitle.line-height
        public static let typeSheetTitleLineHeight: CGFloat = 28
        /// platform.type.sheetTitle.weight
        public static let typeSheetTitleWeight: SwiftUI.Font.Weight = .semibold
        /// platform.type.cardTitle.size
        public static let typeCardTitleSize: CGFloat = 20
        /// platform.type.cardTitle.line-height
        public static let typeCardTitleLineHeight: CGFloat = 25
        /// platform.type.cardTitle.weight
        public static let typeCardTitleWeight: SwiftUI.Font.Weight = .semibold
        /// platform.type.listTitle.size
        public static let typeListTitleSize: CGFloat = 16
        /// platform.type.listTitle.line-height
        public static let typeListTitleLineHeight: CGFloat = 21
        /// platform.type.listTitle.weight
        public static let typeListTitleWeight: SwiftUI.Font.Weight = .semibold
        /// platform.type.rowTitle.size
        public static let typeRowTitleSize: CGFloat = 15
        /// platform.type.rowTitle.line-height
        public static let typeRowTitleLineHeight: CGFloat = 20
        /// platform.type.rowTitle.weight
        public static let typeRowTitleWeight: SwiftUI.Font.Weight = .semibold
        /// platform.type.rowBody.size
        public static let typeRowBodySize: CGFloat = 15
        /// platform.type.rowBody.line-height
        public static let typeRowBodyLineHeight: CGFloat = 20
        /// platform.type.rowBody.weight
        public static let typeRowBodyWeight: SwiftUI.Font.Weight = .regular
        /// platform.type.rowDetail.size
        public static let typeRowDetailSize: CGFloat = 12
        /// platform.type.rowDetail.line-height
        public static let typeRowDetailLineHeight: CGFloat = 16
        /// platform.type.rowDetail.weight
        public static let typeRowDetailWeight: SwiftUI.Font.Weight = .regular
        /// platform.type.body.size
        public static let typeBodySize: CGFloat = 17
        /// platform.type.body.line-height
        public static let typeBodyLineHeight: CGFloat = 22
        /// platform.type.body.weight
        public static let typeBodyWeight: SwiftUI.Font.Weight = .regular
        /// platform.type.input.size
        public static let typeInputSize: CGFloat = 17
        /// platform.type.input.line-height
        public static let typeInputLineHeight: CGFloat = 22
        /// platform.type.input.weight
        public static let typeInputWeight: SwiftUI.Font.Weight = .regular
        /// platform.type.description.size
        public static let typeDescriptionSize: CGFloat = 16
        /// platform.type.description.line-height
        public static let typeDescriptionLineHeight: CGFloat = 21
        /// platform.type.description.weight
        public static let typeDescriptionWeight: SwiftUI.Font.Weight = .regular
        /// platform.type.button.size
        public static let typeButtonSize: CGFloat = 16
        /// platform.type.button.line-height
        public static let typeButtonLineHeight: CGFloat = 21
        /// platform.type.button.weight
        public static let typeButtonWeight: SwiftUI.Font.Weight = .semibold
        /// platform.type.sectionHeader.size
        public static let typeSectionHeaderSize: CGFloat = 15
        /// platform.type.sectionHeader.line-height
        public static let typeSectionHeaderLineHeight: CGFloat = 20
        /// platform.type.sectionHeader.weight
        public static let typeSectionHeaderWeight: SwiftUI.Font.Weight = .semibold
        /// platform.type.chip.size
        public static let typeChipSize: CGFloat = 15
        /// platform.type.chip.line-height
        public static let typeChipLineHeight: CGFloat = 20
        /// platform.type.chip.weight
        public static let typeChipWeight: SwiftUI.Font.Weight = .regular
        /// platform.type.helper.size
        public static let typeHelperSize: CGFloat = 13
        /// platform.type.helper.line-height
        public static let typeHelperLineHeight: CGFloat = 18
        /// platform.type.helper.weight
        public static let typeHelperWeight: SwiftUI.Font.Weight = .regular
        /// platform.type.status.size
        public static let typeStatusSize: CGFloat = 13
        /// platform.type.status.line-height
        public static let typeStatusLineHeight: CGFloat = 18
        /// platform.type.status.weight
        public static let typeStatusWeight: SwiftUI.Font.Weight = .semibold
        /// platform.type.caption.size
        public static let typeCaptionSize: CGFloat = 12
        /// platform.type.caption.line-height
        public static let typeCaptionLineHeight: CGFloat = 16
        /// platform.type.caption.weight
        public static let typeCaptionWeight: SwiftUI.Font.Weight = .regular
        /// platform.type.label.size
        public static let typeLabelSize: CGFloat = 12
        /// platform.type.label.line-height
        public static let typeLabelLineHeight: CGFloat = 16
        /// platform.type.label.weight
        public static let typeLabelWeight: SwiftUI.Font.Weight = .semibold
        /// platform.type.micro.size
        public static let typeMicroSize: CGFloat = 11
        /// platform.type.micro.line-height
        public static let typeMicroLineHeight: CGFloat = 13
        /// platform.type.micro.weight
        public static let typeMicroWeight: SwiftUI.Font.Weight = .regular
        /// platform.type.cardLabel.size
        public static let typeCardLabelSize: CGFloat = 12
        /// platform.type.cardLabel.weight
        public static let typeCardLabelWeight: SwiftUI.Font.Weight = .semibold
        /// platform.type.cardLabel.line-height
        public static let typeCardLabelLineHeight: CGFloat = 16
    }

    public enum Radius {
        /// radius.scale.none
        public static let scaleNone: CGFloat = 0
        /// radius.scale.xs
        public static let scaleXs: CGFloat = 4
        /// radius.scale.s
        public static let scaleS: CGFloat = 8
        /// radius.scale.m
        public static let scaleM: CGFloat = 16
        /// radius.scale.l
        public static let scaleL: CGFloat = 20
        /// radius.scale.xl
        public static let scaleXl: CGFloat = 28
        /// radius.scale.full
        public static let scaleFull: CGFloat = 9999
        /// radius.layout.card
        public static let layoutCard: CGFloat = 16
        /// radius.layout.tile
        public static let layoutTile: CGFloat = 20
        /// radius.layout.sheet
        public static let layoutSheet: CGFloat = 28
        /// radius.layout.inner
        public static let layoutInner: CGFloat = 8
        /// radius.layout.tag
        public static let layoutTag: CGFloat = 8
        /// radius.layout.bubble-own
        public static let layoutBubbleOwn: CGFloat = 20
        /// radius.layout.bubble-tail
        public static let layoutBubbleTail: CGFloat = 0
        /// radius.layout.pill
        public static let layoutPill: CGFloat = 12
    }

    public enum Size {
        /// size.icon.xs
        public static let iconXs: CGFloat = 12
        /// size.icon.small
        public static let iconSmall: CGFloat = 16
        /// size.icon.medium
        public static let iconMedium: CGFloat = 20
        /// size.icon.large
        public static let iconLarge: CGFloat = 24
        /// size.icon.xl
        public static let iconXl: CGFloat = 32
        /// size.icon.xxl
        public static let iconXxl: CGFloat = 48
        /// size.control.height-small
        public static let controlHeightSmall: CGFloat = 32
        /// size.control.height-medium
        public static let controlHeightMedium: CGFloat = 44
        /// size.control.height-regular
        public static let controlHeightRegular: CGFloat = 48
        /// size.control.height-large
        public static let controlHeightLarge: CGFloat = 56
        /// size.control.min-tap-target
        public static let controlMinTapTarget: CGFloat = 44
        /// size.avatar.xxs
        public static let avatarXxs: CGFloat = 20
        /// size.avatar.xs
        public static let avatarXs: CGFloat = 24
        /// size.avatar.small
        public static let avatarSmall: CGFloat = 32
        /// size.avatar.medium
        public static let avatarMedium: CGFloat = 40
        /// size.avatar.list
        public static let avatarList: CGFloat = 52
        /// size.avatar.chat-list-compact
        public static let avatarChatListCompact: CGFloat = 50
        /// size.avatar.chat-list
        public static let avatarChatList: CGFloat = 60
        /// size.avatar.large
        public static let avatarLarge: CGFloat = 64
        /// size.avatar.profile
        public static let avatarProfile: CGFloat = 80
        /// size.avatar.xl
        public static let avatarXl: CGFloat = 96
        /// size.layout.row-icon
        public static let layoutRowIcon: CGFloat = 24
        /// size.layout.row-avatar
        public static let layoutRowAvatar: CGFloat = 40
        /// size.layout.pill-height
        public static let layoutPillHeight: CGFloat = 36
        /// size.illustration.small
        public static let illustrationSmall: CGFloat = 64
        /// size.illustration.medium
        public static let illustrationMedium: CGFloat = 96
        /// size.illustration.large
        public static let illustrationLarge: CGFloat = 120
        /// size.illustration.xl
        public static let illustrationXl: CGFloat = 160
        /// size.illustration.xxl
        public static let illustrationXxl: CGFloat = 200
        /// size.illustration.hero
        public static let illustrationHero: CGFloat = 280
        /// size.layout.recap-width
        public static let layoutRecapWidth: CGFloat = 280
        /// size.layout.recap-height
        public static let layoutRecapHeight: CGFloat = 200
        /// size.layout.food-tile-height
        public static let layoutFoodTileHeight: CGFloat = 120
        /// size.web.breakpoint.sm
        public static let webBreakpointSm: CGFloat = 640
        /// size.web.breakpoint.md
        public static let webBreakpointMd: CGFloat = 768
        /// size.web.breakpoint.lg
        public static let webBreakpointLg: CGFloat = 1024
        /// size.web.breakpoint.xl
        public static let webBreakpointXl: CGFloat = 1280
        /// size.web.content-width
        public static let webContentWidth: CGFloat = 1200
        /// size.layout.state-art
        public static let layoutStateArt: CGFloat = 160
        /// size.layout.state-text-width
        public static let layoutStateTextWidth: CGFloat = 320
        /// size.layout.tag-height
        public static let layoutTagHeight: CGFloat = 20
        /// size.layout.field-height
        public static let layoutFieldHeight: CGFloat = 48
    }

    public enum Spacing {
        /// spacing.scale.xxs
        public static let scaleXxs: CGFloat = 2
        /// spacing.scale.xs
        public static let scaleXs: CGFloat = 4
        /// spacing.scale.small
        public static let scaleSmall: CGFloat = 8
        /// spacing.scale.compact
        public static let scaleCompact: CGFloat = 12
        /// spacing.scale.medium
        public static let scaleMedium: CGFloat = 16
        /// spacing.scale.comfortable
        public static let scaleComfortable: CGFloat = 20
        /// spacing.scale.large
        public static let scaleLarge: CGFloat = 24
        /// spacing.scale.xl
        public static let scaleXl: CGFloat = 32
        /// spacing.scale.section
        public static let scaleSection: CGFloat = 40
        /// spacing.scale.xxl
        public static let scaleXxl: CGFloat = 48
        /// spacing.scale.xxxl
        public static let scaleXxxl: CGFloat = 64
        /// spacing.scale.hero
        public static let scaleHero: CGFloat = 96
        /// spacing.optical.6
        public static let optical6: CGFloat = 6
        /// spacing.optical.10
        public static let optical10: CGFloat = 10
        /// spacing.optical.14
        public static let optical14: CGFloat = 14
        /// spacing.optical.28
        public static let optical28: CGFloat = 28
        /// spacing.layout.screen-margin
        public static let layoutScreenMargin: CGFloat = 16
        /// spacing.layout.section-spacing
        public static let layoutSectionSpacing: CGFloat = 32
        /// spacing.layout.section-header-gap
        public static let layoutSectionHeaderGap: CGFloat = 12
        /// spacing.layout.card-spacing
        public static let layoutCardSpacing: CGFloat = 12
        /// spacing.layout.card-padding
        public static let layoutCardPadding: CGFloat = 16
        /// spacing.layout.row-padding
        public static let layoutRowPadding: CGFloat = 12
        /// spacing.layout.row-gap
        public static let layoutRowGap: CGFloat = 12
        /// spacing.layout.row-text-gap
        public static let layoutRowTextGap: CGFloat = 4
        /// spacing.layout.title-gap
        public static let layoutTitleGap: CGFloat = 8
        /// spacing.layout.sheet-margin
        public static let layoutSheetMargin: CGFloat = 24
        /// spacing.layout.sheet-bottom-inset
        public static let layoutSheetBottomInset: CGFloat = 8
        /// spacing.layout.button-padding
        public static let layoutButtonPadding: CGFloat = 16
        /// spacing.layout.pill-padding
        public static let layoutPillPadding: CGFloat = 16
        /// spacing.layout.bubble-padding-v
        public static let layoutBubblePaddingV: CGFloat = 8
        /// spacing.layout.bubble-padding-h
        public static let layoutBubblePaddingH: CGFloat = 12
        /// spacing.layout.bubble-run-gap
        public static let layoutBubbleRunGap: CGFloat = 2
        /// spacing.layout.bubble-turn-gap
        public static let layoutBubbleTurnGap: CGFloat = 16
        /// spacing.layout.sheet-top
        public static let layoutSheetTop: CGFloat = 24
        /// spacing.layout.block-gap
        public static let layoutBlockGap: CGFloat = 24
    }

    public enum Stroke {
        /// stroke.hairline
        public static let hairline: CGFloat = 0.5
        /// stroke.thin
        public static let thin: CGFloat = 1
        /// stroke.medium
        public static let medium: CGFloat = 1.5
        /// stroke.thick
        public static let thick: CGFloat = 2
        /// stroke.heavy
        public static let heavy: CGFloat = 3
        /// stroke.divider
        public static let divider: CGFloat = 0.5
        /// stroke.border
        public static let border: CGFloat = 1
        /// stroke.selection
        public static let selection: CGFloat = 1.5
        /// stroke.focus
        public static let focus: CGFloat = 2
        /// stroke.quote-rule
        public static let quoteRule: CGFloat = 3
    }

    public enum Text {
        /// text.scale-ios.large-title.regular
        public static let scaleIosLargeTitleRegular = TextStyle(fontFamily: "DM Sans", fontSize: 34, lineHeight: 41, weight: .regular, italic: false, tracking: -0.884)
        /// text.scale-ios.large-title.emphasized
        public static let scaleIosLargeTitleEmphasized = TextStyle(fontFamily: "DM Sans", fontSize: 34, lineHeight: 41, weight: .bold, italic: false, tracking: -0.884)
        /// text.scale-ios.title-1.regular
        public static let scaleIosTitle1Regular = TextStyle(fontFamily: "DM Sans", fontSize: 28, lineHeight: 34, weight: .regular, italic: false, tracking: -0.728)
        /// text.scale-ios.title-1.emphasized
        public static let scaleIosTitle1Emphasized = TextStyle(fontFamily: "DM Sans", fontSize: 28, lineHeight: 34, weight: .bold, italic: false, tracking: -0.728)
        /// text.scale-ios.title-2.regular
        public static let scaleIosTitle2Regular = TextStyle(fontFamily: "DM Sans", fontSize: 22, lineHeight: 28, weight: .regular, italic: false, tracking: -0.572)
        /// text.scale-ios.title-2.emphasized
        public static let scaleIosTitle2Emphasized = TextStyle(fontFamily: "DM Sans", fontSize: 22, lineHeight: 28, weight: .bold, italic: false, tracking: -0.572)
        /// text.scale-ios.title-3.regular
        public static let scaleIosTitle3Regular = TextStyle(fontFamily: "DM Sans", fontSize: 20, lineHeight: 25, weight: .regular, italic: false, tracking: -0.52)
        /// text.scale-ios.title-3.emphasized
        public static let scaleIosTitle3Emphasized = TextStyle(fontFamily: "DM Sans", fontSize: 20, lineHeight: 25, weight: .semibold, italic: false, tracking: -0.52)
        /// text.scale-ios.headline.regular
        public static let scaleIosHeadlineRegular = TextStyle(fontFamily: "DM Sans", fontSize: 18, lineHeight: 22, weight: .regular, italic: false, tracking: -0.468)
        /// text.scale-ios.headline.emphasized
        public static let scaleIosHeadlineEmphasized = TextStyle(fontFamily: "DM Sans", fontSize: 18, lineHeight: 22, weight: .semibold, italic: false, tracking: -0.468)
        /// text.scale-ios.body.regular
        public static let scaleIosBodyRegular = TextStyle(fontFamily: "DM Sans", fontSize: 17, lineHeight: 22, weight: .regular, italic: false, tracking: -0.442)
        /// text.scale-ios.body.emphasized
        public static let scaleIosBodyEmphasized = TextStyle(fontFamily: "DM Sans", fontSize: 17, lineHeight: 22, weight: .semibold, italic: false, tracking: -0.442)
        /// text.scale-ios.callout.regular
        public static let scaleIosCalloutRegular = TextStyle(fontFamily: "DM Sans", fontSize: 16, lineHeight: 21, weight: .regular, italic: false, tracking: -0.416)
        /// text.scale-ios.callout.emphasized
        public static let scaleIosCalloutEmphasized = TextStyle(fontFamily: "DM Sans", fontSize: 16, lineHeight: 21, weight: .semibold, italic: false, tracking: -0.416)
        /// text.scale-ios.subhead.regular
        public static let scaleIosSubheadRegular = TextStyle(fontFamily: "DM Sans", fontSize: 15, lineHeight: 20, weight: .regular, italic: false, tracking: -0.39)
        /// text.scale-ios.subhead.emphasized
        public static let scaleIosSubheadEmphasized = TextStyle(fontFamily: "DM Sans", fontSize: 15, lineHeight: 20, weight: .semibold, italic: false, tracking: -0.39)
        /// text.scale-ios.footnote.regular
        public static let scaleIosFootnoteRegular = TextStyle(fontFamily: "DM Sans", fontSize: 13, lineHeight: 18, weight: .regular, italic: false, tracking: -0.338)
        /// text.scale-ios.footnote.emphasized
        public static let scaleIosFootnoteEmphasized = TextStyle(fontFamily: "DM Sans", fontSize: 13, lineHeight: 18, weight: .semibold, italic: false, tracking: -0.338)
        /// text.scale-ios.caption-1.regular
        public static let scaleIosCaption1Regular = TextStyle(fontFamily: "DM Sans", fontSize: 12, lineHeight: 16, weight: .regular, italic: false, tracking: -0.312)
        /// text.scale-ios.caption-1.emphasized
        public static let scaleIosCaption1Emphasized = TextStyle(fontFamily: "DM Sans", fontSize: 12, lineHeight: 16, weight: .semibold, italic: false, tracking: -0.312)
        /// text.scale-ios.caption-2.regular
        public static let scaleIosCaption2Regular = TextStyle(fontFamily: "DM Sans", fontSize: 11, lineHeight: 13, weight: .regular, italic: false, tracking: -0.286)
        /// text.scale-ios.caption-2.emphasized
        public static let scaleIosCaption2Emphasized = TextStyle(fontFamily: "DM Sans", fontSize: 11, lineHeight: 13, weight: .semibold, italic: false, tracking: -0.286)
        /// text.role.hero
        public static let roleHero = TextStyle(fontFamily: "DM Sans", fontSize: 34, lineHeight: 41, weight: .bold, italic: false, tracking: -0.884)
        /// text.role.screenTitle
        public static let roleScreenTitle = TextStyle(fontFamily: "DM Sans", fontSize: 28, lineHeight: 34, weight: .bold, italic: false, tracking: -0.728)
        /// text.role.sheetTitle
        public static let roleSheetTitle = TextStyle(fontFamily: "DM Sans", fontSize: 22, lineHeight: 28, weight: .semibold, italic: false, tracking: -0.572)
        /// text.role.cardTitle
        public static let roleCardTitle = TextStyle(fontFamily: "DM Sans", fontSize: 20, lineHeight: 25, weight: .semibold, italic: false, tracking: -0.52)
        /// text.role.listTitle
        public static let roleListTitle = TextStyle(fontFamily: "DM Sans", fontSize: 16, lineHeight: 21, weight: .semibold, italic: false, tracking: -0.416)
        /// text.role.body
        public static let roleBody = TextStyle(fontFamily: "DM Sans", fontSize: 17, lineHeight: 22, weight: .regular, italic: false, tracking: -0.442)
        /// text.role.input
        public static let roleInput = TextStyle(fontFamily: "DM Sans", fontSize: 17, lineHeight: 22, weight: .regular, italic: false, tracking: -0.442)
        /// text.role.description
        public static let roleDescription = TextStyle(fontFamily: "DM Sans", fontSize: 16, lineHeight: 21, weight: .regular, italic: false, tracking: -0.416)
        /// text.role.button
        public static let roleButton = TextStyle(fontFamily: "DM Sans", fontSize: 16, lineHeight: 21, weight: .semibold, italic: false, tracking: -0.416)
        /// text.role.rowTitle
        public static let roleRowTitle = TextStyle(fontFamily: "DM Sans", fontSize: 15, lineHeight: 20, weight: .semibold, italic: false, tracking: -0.39)
        /// text.role.rowBody
        public static let roleRowBody = TextStyle(fontFamily: "DM Sans", fontSize: 15, lineHeight: 20, weight: .regular, italic: false, tracking: -0.39)
        /// text.role.sectionHeader
        public static let roleSectionHeader = TextStyle(fontFamily: "DM Sans", fontSize: 15, lineHeight: 20, weight: .semibold, italic: false, tracking: -0.39)
        /// text.role.chip
        public static let roleChip = TextStyle(fontFamily: "DM Sans", fontSize: 15, lineHeight: 20, weight: .regular, italic: false, tracking: -0.39)
        /// text.role.helper
        public static let roleHelper = TextStyle(fontFamily: "DM Sans", fontSize: 13, lineHeight: 18, weight: .regular, italic: false, tracking: -0.338)
        /// text.role.status
        public static let roleStatus = TextStyle(fontFamily: "DM Sans", fontSize: 13, lineHeight: 18, weight: .semibold, italic: false, tracking: -0.338)
        /// text.role.rowDetail
        public static let roleRowDetail = TextStyle(fontFamily: "DM Sans", fontSize: 12, lineHeight: 16, weight: .regular, italic: false, tracking: -0.312)
        /// text.role.caption
        public static let roleCaption = TextStyle(fontFamily: "DM Sans", fontSize: 12, lineHeight: 16, weight: .regular, italic: false, tracking: -0.312)
        /// text.role.label
        public static let roleLabel = TextStyle(fontFamily: "DM Sans", fontSize: 12, lineHeight: 16, weight: .semibold, italic: false, tracking: -0.312)
        /// text.role.micro
        public static let roleMicro = TextStyle(fontFamily: "DM Sans", fontSize: 11, lineHeight: 13, weight: .regular, italic: false, tracking: -0.286)
        /// text.role.appBarTitle
        public static let roleAppBarTitle = TextStyle(fontFamily: "DM Sans", fontSize: 17, lineHeight: 22, weight: .semibold, italic: false, tracking: -0.442)
        /// text.scale-android.displayLarge
        public static let scaleAndroidDisplayLarge = TextStyle(fontFamily: "DM Sans", fontSize: 57, lineHeight: 64, weight: .regular, italic: false, tracking: -1.482)
        /// text.scale-android.displayMedium
        public static let scaleAndroidDisplayMedium = TextStyle(fontFamily: "DM Sans", fontSize: 45, lineHeight: 52, weight: .regular, italic: false, tracking: -1.17)
        /// text.scale-android.displaySmall
        public static let scaleAndroidDisplaySmall = TextStyle(fontFamily: "DM Sans", fontSize: 36, lineHeight: 44, weight: .regular, italic: false, tracking: -0.936)
        /// text.scale-android.headlineLarge
        public static let scaleAndroidHeadlineLarge = TextStyle(fontFamily: "DM Sans", fontSize: 32, lineHeight: 40, weight: .regular, italic: false, tracking: -0.832)
        /// text.scale-android.headlineMedium
        public static let scaleAndroidHeadlineMedium = TextStyle(fontFamily: "DM Sans", fontSize: 28, lineHeight: 36, weight: .regular, italic: false, tracking: -0.728)
        /// text.scale-android.headlineSmall
        public static let scaleAndroidHeadlineSmall = TextStyle(fontFamily: "DM Sans", fontSize: 24, lineHeight: 32, weight: .regular, italic: false, tracking: -0.624)
        /// text.scale-android.titleLarge
        public static let scaleAndroidTitleLarge = TextStyle(fontFamily: "DM Sans", fontSize: 22, lineHeight: 28, weight: .regular, italic: false, tracking: -0.572)
        /// text.scale-android.titleMedium
        public static let scaleAndroidTitleMedium = TextStyle(fontFamily: "DM Sans", fontSize: 16, lineHeight: 24, weight: .semibold, italic: false, tracking: -0.416)
        /// text.scale-android.titleSmall
        public static let scaleAndroidTitleSmall = TextStyle(fontFamily: "DM Sans", fontSize: 14, lineHeight: 20, weight: .semibold, italic: false, tracking: -0.364)
        /// text.scale-android.bodyLarge
        public static let scaleAndroidBodyLarge = TextStyle(fontFamily: "DM Sans", fontSize: 16, lineHeight: 24, weight: .regular, italic: false, tracking: -0.416)
        /// text.scale-android.bodyMedium
        public static let scaleAndroidBodyMedium = TextStyle(fontFamily: "DM Sans", fontSize: 14, lineHeight: 20, weight: .regular, italic: false, tracking: -0.364)
        /// text.scale-android.bodySmall
        public static let scaleAndroidBodySmall = TextStyle(fontFamily: "DM Sans", fontSize: 12, lineHeight: 16, weight: .regular, italic: false, tracking: -0.312)
        /// text.scale-android.labelLarge
        public static let scaleAndroidLabelLarge = TextStyle(fontFamily: "DM Sans", fontSize: 14, lineHeight: 20, weight: .semibold, italic: false, tracking: -0.364)
        /// text.scale-android.labelMedium
        public static let scaleAndroidLabelMedium = TextStyle(fontFamily: "DM Sans", fontSize: 12, lineHeight: 16, weight: .semibold, italic: false, tracking: -0.312)
        /// text.scale-android.labelSmall
        public static let scaleAndroidLabelSmall = TextStyle(fontFamily: "DM Sans", fontSize: 11, lineHeight: 16, weight: .semibold, italic: false, tracking: -0.286)
        /// text.scale-ios.callout.medium
        public static let scaleIosCalloutMedium = TextStyle(fontFamily: "DM Sans", fontSize: 16, lineHeight: 21, weight: .medium, italic: false, tracking: -0.416)
        /// text.scale-ios.caption-1.medium
        public static let scaleIosCaption1Medium = TextStyle(fontFamily: "DM Sans", fontSize: 12, lineHeight: 16, weight: .medium, italic: false, tracking: -0.312)
        /// text.scale-ios.caption-2.medium
        public static let scaleIosCaption2Medium = TextStyle(fontFamily: "DM Sans", fontSize: 11, lineHeight: 13, weight: .medium, italic: false, tracking: -0.286)
        /// text.scale-ios.subhead.italic
        public static let scaleIosSubheadItalic = TextStyle(fontFamily: "DM Sans", fontSize: 15, lineHeight: 20, weight: .regular, italic: true, tracking: -0.39)
        /// text.role.cardLabel
        public static let roleCardLabel = TextStyle(fontFamily: "DM Sans", fontSize: 12, lineHeight: 16, weight: .semibold, italic: false, tracking: -0.312)
    }

    public enum Typography {
        /// typography.family.base
        public static let familyBase: String = "DM Sans"
        /// typography.ios.size.large-title
        public static let iosSizeLargeTitle: CGFloat = 34
        /// typography.ios.size.title1
        public static let iosSizeTitle1: CGFloat = 28
        /// typography.ios.size.title2
        public static let iosSizeTitle2: CGFloat = 22
        /// typography.ios.size.title3
        public static let iosSizeTitle3: CGFloat = 20
        /// typography.ios.size.headline
        public static let iosSizeHeadline: CGFloat = 18
        /// typography.ios.size.body
        public static let iosSizeBody: CGFloat = 17
        /// typography.ios.size.callout
        public static let iosSizeCallout: CGFloat = 16
        /// typography.ios.size.subhead
        public static let iosSizeSubhead: CGFloat = 15
        /// typography.ios.size.footnote
        public static let iosSizeFootnote: CGFloat = 13
        /// typography.ios.size.caption1
        public static let iosSizeCaption1: CGFloat = 12
        /// typography.ios.size.caption2
        public static let iosSizeCaption2: CGFloat = 11
        /// typography.ios.line-height.large-title
        public static let iosLineHeightLargeTitle: CGFloat = 41
        /// typography.ios.line-height.title1
        public static let iosLineHeightTitle1: CGFloat = 34
        /// typography.ios.line-height.title2
        public static let iosLineHeightTitle2: CGFloat = 28
        /// typography.ios.line-height.title3
        public static let iosLineHeightTitle3: CGFloat = 25
        /// typography.ios.line-height.headline
        public static let iosLineHeightHeadline: CGFloat = 22
        /// typography.ios.line-height.body
        public static let iosLineHeightBody: CGFloat = 22
        /// typography.ios.line-height.callout
        public static let iosLineHeightCallout: CGFloat = 21
        /// typography.ios.line-height.subhead
        public static let iosLineHeightSubhead: CGFloat = 20
        /// typography.ios.line-height.footnote
        public static let iosLineHeightFootnote: CGFloat = 18
        /// typography.ios.line-height.caption1
        public static let iosLineHeightCaption1: CGFloat = 16
        /// typography.ios.line-height.caption2
        public static let iosLineHeightCaption2: CGFloat = 13
        /// typography.tracking.latin-percent
        public static let trackingLatinPercent: Double = -0.026
        /// typography.android.size.display-large
        public static let androidSizeDisplayLarge: CGFloat = 57
        /// typography.android.line-height.display-large
        public static let androidLineHeightDisplayLarge: CGFloat = 64
        /// typography.android.size.display-medium
        public static let androidSizeDisplayMedium: CGFloat = 45
        /// typography.android.line-height.display-medium
        public static let androidLineHeightDisplayMedium: CGFloat = 52
        /// typography.android.size.display-small
        public static let androidSizeDisplaySmall: CGFloat = 36
        /// typography.android.line-height.display-small
        public static let androidLineHeightDisplaySmall: CGFloat = 44
        /// typography.android.size.headline-large
        public static let androidSizeHeadlineLarge: CGFloat = 32
        /// typography.android.line-height.headline-large
        public static let androidLineHeightHeadlineLarge: CGFloat = 40
        /// typography.android.size.headline-medium
        public static let androidSizeHeadlineMedium: CGFloat = 28
        /// typography.android.line-height.headline-medium
        public static let androidLineHeightHeadlineMedium: CGFloat = 36
        /// typography.android.size.headline-small
        public static let androidSizeHeadlineSmall: CGFloat = 24
        /// typography.android.line-height.headline-small
        public static let androidLineHeightHeadlineSmall: CGFloat = 32
        /// typography.android.size.title-large
        public static let androidSizeTitleLarge: CGFloat = 22
        /// typography.android.line-height.title-large
        public static let androidLineHeightTitleLarge: CGFloat = 28
        /// typography.android.size.title-medium
        public static let androidSizeTitleMedium: CGFloat = 16
        /// typography.android.line-height.title-medium
        public static let androidLineHeightTitleMedium: CGFloat = 24
        /// typography.android.size.title-small
        public static let androidSizeTitleSmall: CGFloat = 14
        /// typography.android.line-height.title-small
        public static let androidLineHeightTitleSmall: CGFloat = 20
        /// typography.android.size.body-large
        public static let androidSizeBodyLarge: CGFloat = 16
        /// typography.android.line-height.body-large
        public static let androidLineHeightBodyLarge: CGFloat = 24
        /// typography.android.size.body-medium
        public static let androidSizeBodyMedium: CGFloat = 14
        /// typography.android.line-height.body-medium
        public static let androidLineHeightBodyMedium: CGFloat = 20
        /// typography.android.size.body-small
        public static let androidSizeBodySmall: CGFloat = 12
        /// typography.android.line-height.body-small
        public static let androidLineHeightBodySmall: CGFloat = 16
        /// typography.android.size.label-large
        public static let androidSizeLabelLarge: CGFloat = 14
        /// typography.android.line-height.label-large
        public static let androidLineHeightLabelLarge: CGFloat = 20
        /// typography.android.size.label-medium
        public static let androidSizeLabelMedium: CGFloat = 12
        /// typography.android.line-height.label-medium
        public static let androidLineHeightLabelMedium: CGFloat = 16
        /// typography.android.size.label-small
        public static let androidSizeLabelSmall: CGFloat = 11
        /// typography.android.line-height.label-small
        public static let androidLineHeightLabelSmall: CGFloat = 16
        /// typography.web.size.display-1
        public static let webSizeDisplay1: CGFloat = 48
        /// typography.web.line-height.display-1
        public static let webLineHeightDisplay1: CGFloat = 56
        /// typography.web.size.display-2
        public static let webSizeDisplay2: CGFloat = 64
        /// typography.web.line-height.display-2
        public static let webLineHeightDisplay2: CGFloat = 72
    }
}

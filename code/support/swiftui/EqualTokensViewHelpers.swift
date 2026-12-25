//  Equal design system · the two view helpers the SwiftUI component code calls. This file lives in the design system
//  repository at code/support/swiftui/EqualTokensViewHelpers.swift.
//
//  Add it to the target together with the repository's token file, dist/ios/<Style>/EqualTokens.swift.
//  Leave it out when the target holds the token file the equal-ds plugin generates
//  (kits/generated/swiftui/<Style>/EqualTokens.swift): that file already ends with `equalTextStyle` and `equalShadow`,
//  and the two would clash. For that reason the plugin does not take a copy of this file.
//
//  An elevation in the repository's token file is a list of shadow layers ([EqualTokens.Shadow]); in the plugin's it
//  is one shadow. `equalShadow` takes either.

import SwiftUI

public extension View {
    /// Applies a design-system text style. Scales with Dynamic Type relative to .body; Indic text should set tracking 0 (D2).
    func equalTextStyle(_ style: EqualTokens.TextStyle, relativeTo: SwiftUI.Font.TextStyle = .body) -> some View {
        self.font(.custom(style.fontFamily, size: style.fontSize, relativeTo: relativeTo).weight(style.weight))
            .tracking(style.tracking)
            .lineSpacing(max(0, style.lineHeight - style.fontSize))
    }

    /// One shadow layer.
    func equalShadow(_ shadow: EqualTokens.Shadow) -> some View {
        self.shadow(color: shadow.color, radius: shadow.blur / 2, x: shadow.x, y: shadow.y)
    }

    /// Every layer of an elevation, the first one nearest the view.
    func equalShadow(_ layers: [EqualTokens.Shadow]) -> some View {
        layers.reduce(AnyView(self)) { view, shadow in
            AnyView(view.shadow(color: shadow.color, radius: shadow.blur / 2, x: shadow.x, y: shadow.y))
        }
    }
}

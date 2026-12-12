# Motion

Screens never write a duration, a curve or a spring. They name a role, and the role resolves to the design system's motion.

## Roles

| Role | Use it for | Motion |
| --- | --- | --- |
| Quick | Something leaving, a small state change | 150 ms, ease in |
| Fade | A cross-fade | 200 ms, ease in and out |
| Enter | Something appearing in place | 200 ms, ease out |
| Rise | A new message or card rising in | 250 ms, ease out, from 12 below at 98% |
| Resize | A container changing size | 300 ms, ease out |
| Calm | Layout moving: rows, pills, a swipe settling | The snappy spring (response 0.3, damping 0.9) |
| Pop | A reaction landing | The bouncy spring (0.5, 0.6) |
| Sheet | A sheet settling after a drag | A critically damped spring (0.5, 1.0) |
| Press | A button or chip under a finger | Shrinks to 97%; Equal's mark to 92% |

The first seven are the design system's own durations and springs. Sheet and press are Messages additions: the drawer behind a chat is tuned to a spring that never overshoots.

## The app's own choreography

A few moments have their own timings, kept with the system as Messages additions: Equal thinking (a 2.4 s loop), the swirl when Equal takes a request, a deleted message dissolving (0.7 s), confetti (0.9 s), the status shimmer (1.6 s), the plan card's band of light (every 6 s), the header's ambient glows (a minute or two per drift).

## Rules

- **Reduce Motion:** movement becomes a fade, loops hold still, and decoration (the header's glows, the plan card's light) stops.
- **One bounce.** Only a pressed mark and a landing reaction overshoot. Everything else settles without it.
- **Nothing decorative moves fast.** Ambient motion is slow enough that you notice it only if you look.

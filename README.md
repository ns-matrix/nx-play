# NX Play — V0.2 beta

Browser arcade with Neon Pong, local two-player mode, Easy/Medium/Hard bot mode and QR phone pairing.

## Play
Visit https://ns-matrix.github.io/nx-play/ after deployment. Select Play Now, then choose a mode. Local controls: W/S and arrow keys. Bot mode: W/S or player 1 touch buttons. Phone mode: click Pair Phones, scan the player-specific QR links, then start the match on the host. Phones send up/down input via WebRTC using PeerJS public signaling. Reconnect is attempted automatically. Internet and compatible network conditions are required; restrictive networks may require a TURN server. Pairing links contain random session tokens; share only with intended players.

## Status
Prototype; cross-device browser tests and live deployment verification are pending. Supabase is not connected; no persistent scores or accounts. Racing and Tank Arena are placeholders. The sound toggle is visual only. GitHub Pages hosts the static frontend; no dedicated game server is deployed.

## Deploy
Settings → Pages → Source: GitHub Actions. The included workflow deploys main.


# NX Play controller guide

Scan the PC room QR, select an available avatar, enter a nickname and tap Next. The first connected player is Kingmaker; other players wait for game selection. Kingmaker selects and starts games. Exit lets players leave; Kingmaker can also exit the match.

| Game | Controls | Players |
|---|---|---|
| Neon Pong | Up / down | 1–2 |
| NX Speedway | Left / right, gas, brake, nitro | 1–5 |
| Snake Arena | Four directional buttons, adjustable size and spacing, score, haptics | 1–5 |
| Reaction Party | Tap | 1–5 |
| Crush & Roll | Joystick, Jump, Crush, Roll | 1–2 |

## Crush & Roll
![Controller layout](assets/crush-controller.svg)

The controller rotates 90 degrees in portrait and uses a horizontal layout in landscape. Drag the joystick to move; release to center. Jump launches upward, Crush accelerates descent, Roll increases movement speed. Haptics depend on browser support. The browser game is an original JS recreation inspired by Crush and Roll, not a port of Somnolent Team's Unity binaries. No Windows bridge is needed for the browser version. The legacy bridge is optional and untested.

[Play NX Play](https://ns-matrix.github.io/nx-play/)

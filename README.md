# NX Play — V0.2 beta

Browser arcade with Neon Pong, local two-player mode, Easy/Medium/Hard bot mode and QR phone pairing.

## Play
Visit https://ns-matrix.github.io/nx-play/ after deployment. Select Play Now, then choose a mode. Local controls: W/S and arrow keys. Bot mode: W/S or player 1 touch buttons. Phone mode: click Pair Phones, scan the player-specific QR links, then start the match on the host. Phones send up/down input via WebRTC using PeerJS public signaling. Reconnect is attempted automatically. Internet and compatible network conditions are required; restrictive networks may require a TURN server. Pairing links contain random session tokens; share only with intended players.

## Status
Prototype; cross-device browser tests and live deployment verification are pending. Supabase is not connected; no persistent scores or accounts. Racing and Tank Arena are placeholders. The sound toggle is visual only. GitHub Pages hosts the static frontend; no dedicated game server is deployed.

## Deploy
Settings → Pages → Source: GitHub Actions. The included workflow deploys main.

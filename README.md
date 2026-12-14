# NX Play 🎮

An original AirConsole-inspired browser arcade. **V0.1** includes an animated responsive game library and a playable 2-player local **Neon Pong** game.

## Play
Open `index.html` in a modern browser, or visit the GitHub Pages deployment once enabled. Player 1 uses **W/S**, Player 2 uses **↑/↓**; touch buttons are also available. First to 7 wins. Space pauses.

## Current scope
- Original dark/neon arcade interface
- Responsive game library and local two-player Pong
- Pausing, scoring, collision and restart
- GitHub Pages deployment workflow

## Next milestones (not implemented)
- Supabase project, schema, auth and secure room membership
- QR room pairing and mobile-as-controller real-time play
- Server validation / game authority for multiplayer sessions
- Racing, tank, snake, quiz and other original games
- E2E multiplayer browser tests

**Important:** This version is a local two-player prototype. It does not yet pair phones to another screen or connect to Supabase. GitHub Pages only hosts static files; Supabase backend configuration and credentials must be supplied separately. Never put Supabase service-role/secret keys in browser code.

## Deployment
Go to **Settings → Pages → Build and deployment → Source: GitHub Actions**. The workflow at `.github/workflows/pages.yml` deploys on pushes to `main`. Expected URL: https://ns-matrix.github.io/nx-play/

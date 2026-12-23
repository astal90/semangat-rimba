# Multiplayer readiness audit — 2026-12-23

## Scope
Repository: `astal90/semangat-rimba`. Read-only assessment of `online.js`, `online-config.js`, `alat/supabase.sql`, and `README.md`. No production database or deployment changes have been made.

## Present in source
- Supabase Auth: sign-up, sign-in, password reset and account/character chooser.
- Character data: `public.watak` JSONB records, up to three characters.
- Realtime: zone presence, movement, attack and skill animations, local chat, item drops and global announcements.
- Optional PvP in non-safe zones.
- Windows/Android builds check `version.json` according to README.

## Must verify in the actual Supabase project
1. Project exists, is active and client publishable key points to that project.
2. Email login, confirmation URL and reset URL are configured for the published game origin.
3. `public.watak` table, unique index, grants and row-level policies from `alat/supabase.sql` are installed.
4. Supabase Realtime availability and broadcast/presence authorization are configured as intended.
5. Two different accounts can connect in the same zone and exchange movement/chat events.
6. Windows and Android releases run the same version and online protocol.
7. GitHub Pages deployment is reachable; check the deployment setting on GitHub.

## Security blockers for a public MMO
- The game client sends PvP damage (`event: h`) and the recipient directly applies it: a modified client may forge arbitrarily high damage. Requires server-authoritative combat validation or a trusted game backend.
- The game client writes entire character `data` JSONB directly. Ownership RLS prevents overwriting another person's row, but does not stop modifying its own HP, gold, levels or inventory. Move economy/progression updates to trusted functions/backend, or keep the game explicitly as an untrusted friends-only prototype.
- Broadcast payloads and movement are client-authored; do not treat presence or broadcast messages as trusted identity/state without server-side authorization/validation.
- The SQL file uses `create policy` statements, so re-running it may fail if policies already exist; do not apply blindly to an existing production database.
- `online.js` currently displays Malay UI strings, so a separate, controlled English-only localization pass is needed if English-only is the product requirement.

## Two-player smoke test (after backend checks)
1. Open Windows and Android (or two independent browsers) with separate accounts.
2. Create one character on each; join the same zone.
3. Verify each sees the other and movement updates within a reasonable delay.
4. Verify zone chat and global broadcasts; try rejoin after a network interruption.
5. Save, restart, and verify persistent character data.
6. Test safe-zone PvP prevention and PvP opt-in outside safe zones.
7. Test reconnect/duplicate-login behavior; verify no duplicated or lost items.
8. Confirm browser console and Supabase logs show no permission/network errors.

## Deployment recommendation
Keep `main` untouched. First validate existing Supabase resources and GitHub Pages delivery. Implement authority/security improvements on a feature branch with tests. Merge only after staging passes. GitHub Pages hosts static client files; it is **not** a persistent authoritative multiplayer game server.

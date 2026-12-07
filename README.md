# Rapid Throwables — Minecraft Bedrock 1.21.x

A Bedrock add-on source project containing a Behavior Pack and Resource Pack for custom rapid-use Wind Charge and Snowball items.

## Build
1. Open the **Actions** tab.
2. Run **Build Bedrock Add-on** (or push a commit).
3. Download the `Rapid-Throwables-MCAddon` artifact from the workflow run.
4. Open the downloaded `.mcaddon` with Minecraft for Windows and activate both packs in a world.

## Give commands
- `/give @s rapid:wind_charge`
- `/give @s rapid:snowball`

The custom items use a zero-second item cooldown and vanilla projectile entities. They are separate custom items; they do not replace vanilla items.

## Important behavior notes
- This removes the custom item's configured cooldown. It does not change vanilla projectile physics.
- Wind Charge blast/self-knockback remains vanilla. This add-on does **not** remove wind-charge recoil/knockback.
- Multiplayer use depends on the server allowing custom add-ons.
- Bedrock item schemas can change between 1.21 minor releases. Packaging success is not proof of in-game compatibility on every 1.21.x build.

## Source layout
- `Behavior_Pack/` — item definitions and manifest
- `Resource_Pack/` — textures, atlas and manifest
- `.github/workflows/build.yml` — creates installable `.mcpack` and `.mcaddon` artifacts
- `tools/generate_textures.py` — generates the two PNG item icons during CI

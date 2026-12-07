# Rapid Throwables & Rapid Bow — Minecraft Bedrock 1.21.x

A Bedrock add-on with zero-use-duration throwable items and a custom rapid-fire bow.

## Give commands
- `/give @s rapid:wind_charge`
- `/give @s rapid:snowball`
- `/give @s rapid:rapid_bow`
- `/give @s rapid:arrow 64`

## How to use
- Hold/use Rapid Wind Charge or Rapid Snowball repeatedly. The items use `minecraft:use_modifiers` with a zero-second use duration and a zero-second cooldown.
- Equip Rapid Bow and hold/use to fire without the normal bow draw charge. It accepts both vanilla arrows and Rapid Arrows.
- In Survival, arrows are consumed normally. In Creative, the shooter can use its configured creative ammunition behavior.

## Notes
- These are custom items; vanilla items and vanilla bow behavior are unchanged.
- Wind Charge explosion and player knockback remain vanilla.
- Packaging success does not prove in-game compatibility on every 1.21.x minor version. Test in a world with both packs enabled.

## Build
Push to `main` or run **Build Bedrock Add-on** in GitHub Actions, then download the generated artifact.

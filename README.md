<p align="center">
  <img src="https://github.com/AnCarsenat/alembic/raw/main/pack.png" alt="Alembic" width="256">
</p>

<h1 align="center">Alembic</h1>

<p align="center">
  <strong>Forget every potion recipe you know. In Alembic, each world has its own.</strong>
</p>

<p align="center">
  <a href="https://modrinth.com/datapack/alembic-ancar"><img src="https://img.shields.io/badge/Download-Modrinth-00AF5C?style=for-the-badge&logo=modrinth&logoColor=white" alt="Download on Modrinth"></a>
  <a href="https://github.com/AnCarsenat/alembic"><img src="https://img.shields.io/badge/Source-GitHub-181717?style=for-the-badge&logo=github&logoColor=white" alt="Source on GitHub"></a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Minecraft-26.4%20%7C%2026.4.1-2EA44F" alt="Minecraft 26.4 and 26.4.1">
  <img src="https://img.shields.io/badge/Potions-23-8A2BE2" alt="23 potions">
  <img src="https://img.shields.io/badge/Ingredients-74-orange" alt="74 ingredients">
</p>

---

Alembic replaces vanilla brewing. The world seed decides which ingredients make which potion, so
wikis won't help you: explore, find notes, and experiment.

- **New recipes in every world.** The same seed always gives the same recipes.
- **Two ways to make each potion.** Either ingredient works on its own.
- **Hints to find** in structure chests and on witches.
- **Three new potions:** Recall, Bottled Fire and Strength III.
- **Works in vanilla.** Players need no mods or resource pack.

## How to brew

You still use a brewing stand and blaze powder.

1. **Find the base.** One of 8 ingredients turns water bottles into awkward potions. It may not be
   nether wart.
2. **Add an ingredient.** 46 of the 58 potion ingredients make something in your world.
3. **Improve it.** Making a potion longer, stronger, splash or lingering takes one ingredient each,
   out of 8 candidates.

Every step gives an **Unknown Brew**. Pick it up to see what you made, *then* put it back for the next
step. If the ingredient does nothing in your world, you get **Murky Sludge**.

Common ingredients make simpler potions, and rare ones make the strongest, so you never need an End
item for Swiftness.

## Finding hints

Look for a **Torn Alchemy Note**. It becomes readable when you pick it up.

| Note | Example | Where |
|---|---|---|
| Clue | *Awkward potion, and something that falls from oak leaves* | Dungeons, mineshafts, desert pyramids, jungle temples, igloos, pillager outposts, shipwrecks, ocean ruins, nether fortresses, ruined portals, stronghold corridors, village temples |
| Full recipe | *Awkward potion + Apple* | Stronghold libraries, woodland mansions, ancient cities, bastion treasure rooms, end cities |

Witches killed by a player have a 10% chance to drop a note, usually a clue.

## New potions

| Potion | Effect |
|---|---|
| **Recall** | Takes you back to your bed or respawn anchor. You keep the potion if you have no respawn point. |
| **Bottled Fire** | Throw it to set the ground alight, toss flames around and deal 4 hearts to anything within 2 blocks, including you. |
| **Strength III** | 90 seconds of Strength III. |

## Install

**Datapack:** put the zip in your world's `datapacks` folder, or add it on the *Data Packs* screen when
creating a world. In an open world, run `/reload`.

**Mod:** put the `+mod` jar in your `mods` folder to use Alembic in every world. Fabric needs Fabric API.

You can add Alembic to an existing world. Notes can then appear in any structure chest nobody has opened yet.

## Good to know

- Brewing can't be automated from start to finish with hoppers, because each brew must be picked up.
- Potions found in vanilla loot are unchanged. Server admins can turn off the renewable ones.
- Bottled Fire can burn down builds.
- Datapacks that change brewing recipes, or the same chest and witch loot, may conflict.

<details>
<summary><strong>Admin commands</strong> (operators only, contains spoilers)</summary>

Start with `/function alembic:admin/help`, which has clickable buttons.

| Function | What it does |
|---|---|
| `alembic:admin/recipes` | Lists every recipe, with buttons to change them |
| `alembic:admin/ingredients` | Lists every ingredient, including unused ones |
| `alembic:admin/potion {potion:"healing"}` | Shows what makes a potion |
| `alembic:admin/ingredient {ing:"sugar"}` | Shows what an ingredient makes |
| `alembic:admin/set {potion:"healing",n:1,ing:"sugar"}` | Changes recipe 1 or 2 of a potion. Swaps if the ingredient is taken |
| `alembic:admin/set_base {ing:"nether_wart"}` | Changes what makes awkward potions |
| `alembic:admin/set_modifier {mod:"long",ing:"redstone"}` | Changes `long`, `strong`, `splash` or `lingering` |
| `alembic:admin/give_menu` | Pick a potion from a list |
| `alembic:admin/give {potion:"recall"}` | Gives you a potion |
| `alembic:admin/hint` | Gives you a clue |
| `alembic:admin/hint_recipe` | Gives you a full recipe |
| `alembic:admin/reroll` | Replaces every recipe with new random ones |
| `alembic:admin/restore` | Goes back to the seed's recipes |
| `alembic:admin/toggle_renewable` | Turns renewable vanilla potions off or back on: piglin bartering, trial spawners, wandering traders, and potions dropped by witches |

Notes players already found don't update when recipes change.

</details>

<details>
<summary><strong>Building and releasing</strong></summary>

`datapack/` is generated. Edit `tools/build.py`, then rebuild from the vanilla data:

```bash
mkdir -p build/vanilla
curl -L https://codeload.github.com/misode/mcmeta/tar.gz/refs/tags/26.4-data | tar xz -C build/vanilla
python3 tools/build.py build/vanilla/mcmeta-26.4-data
```

To release, commit the rebuilt `datapack/` and push a version tag. GitHub Actions uploads the zip and
the mod jar to Modrinth, with the tag message as the changelog. It needs a `MODRINTH_TOKEN`
repository secret.

```bash
git tag -a 1.0.0 -m "What changed" && git push origin 1.0.0
```

</details>

## License

Alembic is licensed under the [GNU GPL v3](https://github.com/AnCarsenat/alembic/blob/main/LICENSE) or later.

---

<p align="center">Made by Ancar</p>

#!/usr/bin/env python3
"""Generates the Alembic datapack into ./datapack.

Usage: tools/build.py VANILLA_DATA
VANILLA_DATA is an extracted copy of misode/mcmeta at tag 26.4-data; it is
only used to patch vanilla loot tables and the wandering trader's trades.
"""
import json, shutil, sys
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "datapack"
NS = OUT / "data/alembic"
VANILLA_DATA = Path(sys.argv[1]) / "data/minecraft"
VANILLA = VANILLA_DATA / "loot_table"

RECIPES = 2  # ingredients per potion

# tier -> [(item id, name, clue)]. Each pool must hold at least two more
# ingredients than its tier needs: leftovers brew sludge.
INGREDIENTS = {
    "t1": [
        ("sugar", "Sugar", "something sweet, pressed from a cane"),
        ("spider_eye", "Spider Eye", "something that once watched you in the dark"),
        ("apple", "Apple", "something that falls from oak leaves"),
        ("brown_mushroom", "Brown Mushroom", "something drab that shuns the light"),
        ("red_mushroom", "Red Mushroom", "something spotted that shuns the light"),
        ("kelp", "Kelp", "something that sways beneath the waves"),
        ("honeycomb", "Honeycomb", "something built by a swarm"),
        ("feather", "Feather", "something light, shed by a bird"),
        ("bone_meal", "Bone Meal", "something ground from the dead"),
        ("sweet_berries", "Sweet Berries", "something guarded by thorns in the cold"),
        ("cocoa_beans", "Cocoa Beans", "something that clings to jungle trees"),
        ("ink_sac", "Ink Sac", "something dark from a swimmer"),
        ("clay_ball", "Clay Ball", "something soft from a riverbed"),
        ("beetroot", "Beetroot", "something red pulled from tilled soil"),
        ("rotten_flesh", "Rotten Flesh", "something the undead leave behind"),
        ("string", "String", "something spun by eight legs"),
        ("cactus", "Cactus", "something that stings in the sand"),
        ("lily_pad", "Lily Pad", "something that floats on still water"),
        ("wheat_seeds", "Wheat Seeds", "something hidden in tall grass"),
        ("flint", "Flint", "something sharp found in gravel"),
    ],
    "t2": [
        ("golden_carrot", "Golden Carrot", "a gilded root"),
        ("glistering_melon_slice", "Glistering Melon Slice", "a gilded fruit"),
        ("magma_cream", "Magma Cream", "something slimy that burns"),
        ("pufferfish", "Pufferfish", "a swimmer best left uneaten"),
        ("rabbit_foot", "Rabbit's Foot", "a charm unlucky for its first owner"),
        ("phantom_membrane", "Phantom Membrane", "a gift from sleepless nights"),
        ("slime_ball", "Slimeball", "something that bounces in the swamp"),
        ("cobweb", "Cobweb", "something sticky, taken whole"),
        ("glow_ink_sac", "Glow Ink Sac", "a light from a deep swimmer"),
        ("amethyst_shard", "Amethyst Shard", "something that sings inside a geode"),
        ("blaze_powder", "Blaze Powder", "dust of a burning guardian"),
        ("quartz", "Nether Quartz", "a pale crystal from a red land"),
        ("crimson_fungus", "Crimson Fungus", "a red growth from another world"),
        ("warped_fungus", "Warped Fungus", "a blue growth that hoglins fear"),
        ("prismarine_crystals", "Prismarine Crystals", "a glimmer from a drowned monument"),
        ("glow_berries", "Glow Berries", "a fruit that lights the caves"),
        ("lapis_lazuli", "Lapis Lazuli", "a blue stone loved by enchanters"),
        ("ghast_tear", "Ghast Tear", "the sorrow of a floating giant"),
        ("sea_pickle", "Sea Pickle", "a small lamp on a warm reef"),
        ("twisting_vines", "Twisting Vines", "a vine that climbs in a blue forest"),
        ("weeping_vines", "Weeping Vines", "a vine that hangs in a red forest"),
        ("soul_sand", "Soul Sand", "ground that holds on to your feet"),
        ("gold_nugget", "Gold Nugget", "a crumb of what piglins love"),
        ("poisonous_potato", "Poisonous Potato", "a harvest gone wrong"),
        ("crying_obsidian", "Crying Obsidian", "a dark stone that weeps"),
        ("spore_blossom", "Spore Blossom", "a flower on the roof of a lush cave"),
    ],
    "t3": [
        ("breeze_rod", "Breeze Rod", "the heart of a trial wind"),
        ("turtle_scute", "Turtle Scute", "something outgrown on a beach"),
        ("echo_shard", "Echo Shard", "a fragment from a silent city"),
        ("shulker_shell", "Shulker Shell", "armor from a city at the end"),
        ("chorus_fruit", "Chorus Fruit", "a fruit that never stays put"),
        ("ender_pearl", "Ender Pearl", "the eye of a tall wanderer"),
        ("wither_rose", "Wither Rose", "a flower grown from death"),
        ("nautilus_shell", "Nautilus Shell", "a spiral treasure of the drowned"),
        ("netherite_scrap", "Netherite Scrap", "a scrap of ancient debris"),
        ("torchflower", "Torchflower", "a bloom from a seed sniffed out of the past"),
        ("popped_chorus_fruit", "Popped Chorus Fruit", "a restless fruit, tamed by fire"),
        ("disc_fragment_5", "Disc Fragment", "a broken song from a silent city"),
    ],
}

# One of these turns water bottles into awkward potions; the rest brew sludge.
BASES = [
    ("nether_wart", "Nether Wart", "a growth farmed in the fortress"),
    ("charcoal", "Charcoal", "wood that went through the fire"),
    ("snowball", "Snowball", "a handful of winter"),
    ("vine", "Vines", "something green that climbs jungle walls"),
    ("moss_block", "Moss Block", "the soft floor of a lush cave"),
    ("pointed_dripstone", "Pointed Dripstone", "a stone tooth that grows drop by drop"),
    ("pumpkin", "Pumpkin", "a round face waiting to be carved"),
    ("leather", "Leather", "the hide of a grazing beast"),
]
# Each modifier below takes one of these; the rest brew sludge.
MODIFIER_POOL = [
    ("redstone", "Redstone Dust", "a red dust that carries power"),
    ("glowstone_dust", "Glowstone Dust", "a dust of light from a red ceiling"),
    ("gunpowder", "Gunpowder", "what is left of a silent stalker"),
    ("dragon_breath", "Dragon's Breath", "the bottled breath of the End's ruler"),
    ("fermented_spider_eye", "Fermented Spider Eye", "an eye left to spoil with sugar"),
    ("copper_ingot", "Copper Ingot", "a metal that turns green with age"),
    ("resin_clump", "Resin Clump", "the blood of a pale wood"),
    ("emerald", "Emerald", "what villagers want most"),
]
# modifier -> (note title, vanilla reagent whose recipes define what it does)
MODIFIERS = {"long": ("Longer Potions", "redstone"), "strong": ("Stronger Potions", "glowstone_dust"),
             "splash": ("Splash Potions", "gunpowder"), "lingering": ("Lingering Potions", "dragon_breath")}

def vanilla(p): return f'minecraft:potion[potion_contents={{potion:"minecraft:{p}"}}]'

STRENGTH3 = ('minecraft:potion[potion_contents={custom_effects:[{id:"minecraft:strength",amplifier:2,duration:1800}],custom_color:16762624},'
             'custom_name={text:"Potion of Strength III",italic:false}]')
RECALL = ('minecraft:potion[potion_contents={custom_color:6740479},custom_name={text:"Potion of Recall",italic:false},'
          'lore=[{text:"Returns you to your respawn point",color:"gray",italic:false}],custom_data={alembic:{type:"recall"}}]')
FIRE = ('minecraft:splash_potion[potion_contents={custom_color:16733440},custom_name={text:"Bottled Fire",italic:false},'
        'lore=[{text:"Bursts into flames on impact",color:"gray",italic:false}],custom_data={alembic:{type:"fire"}}]')
SLUDGE = ('minecraft:potion[potion_contents={custom_effects:[{id:"minecraft:nausea",amplifier:0,duration:200}],custom_color:5523000},'
          'custom_name={text:"Murky Sludge",italic:false}]')

# tier -> [(potion key, name, item)]
POTIONS = {
    "t1": [(p, n, vanilla(p)) for p, n in [
        ("swiftness", "Swiftness"), ("slowness", "Slowness"), ("leaping", "Leaping"), ("poison", "Poison"),
        ("weakness", "Weakness"), ("night_vision", "Night Vision"), ("healing", "Healing"),
        ("water_breathing", "Water Breathing")]],
    "t2": [(p, n, vanilla(p)) for p, n in [
        ("harming", "Harming"), ("fire_resistance", "Fire Resistance"), ("strength", "Strength"),
        ("invisibility", "Invisibility"), ("slow_falling", "Slow Falling"), ("regeneration", "Regeneration"),
        ("wind_charged", "Wind Charging"), ("oozing", "Oozing"), ("weaving", "Weaving"),
        ("infested", "Infestation"), ("freezing", "Freezing")]],
    "t3": [("turtle_master", "the Turtle Master", vanilla("turtle_master")),
           ("strength_3", "Strength III", STRENGTH3), ("recall", "Recall", RECALL), ("fire", "Bottled Fire", FIRE)],
}

# chest table -> (note weight, no-note weight, note kind)
CHESTS = {
    "simple_dungeon": (1, 1, "clue"), "abandoned_mineshaft": (1, 2, "clue"), "desert_pyramid": (1, 2, "clue"),
    "jungle_temple": (1, 1, "clue"), "igloo_chest": (1, 0, "clue"), "pillager_outpost": (1, 1, "clue"),
    "shipwreck_supply": (1, 2, "clue"), "underwater_ruin_big": (1, 2, "clue"), "nether_bridge": (1, 1, "clue"),
    "ruined_portal": (1, 3, "clue"), "stronghold_corridor": (1, 1, "clue"), "village/village_temple": (1, 1, "clue"),
    "stronghold_library": (1, 0, "recipe"), "woodland_mansion": (1, 1, "recipe"), "ancient_city": (1, 2, "recipe"),
    "bastion_treasure": (1, 1, "recipe"), "end_city_treasure": (1, 2, "recipe"),
}

def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text.rstrip("\n") + "\n")
def js(path, obj): write(path, json.dumps(obj, indent=2))
def fn(name, *lines): write(NS / f"function/{name}.mcfunction", "\n".join(lines))
def note(kind): return {"minecraft:custom_data": {"alembic": {"type": "note", "kind": kind}},
                        "minecraft:custom_name": {"text": "Torn Alchemy Note", "italic": False},
                        "minecraft:max_stack_size": 1}

for t in POTIONS:
    assert len(INGREDIENTS[t]) >= len(POTIONS[t]) * RECIPES + 2
names = [i for pool in (*INGREDIENTS.values(), BASES, MODIFIER_POOL) for i, _, _ in pool]
assert len(names) == len(set(names)), "an ingredient is in two pools"
if OUT.exists(): shutil.rmtree(OUT)

js(OUT / "pack.mcmeta", {"pack": {"description": "Alembic: every world brews differently", "min_format": [129, 0], "max_format": [129, 0]}})
shutil.copy(OUT.parent / "pack.png", OUT / "pack.png")
# Every vanilla brewing recipe is replaced by one that needs a barrier. A pack.mcmeta
# filter would be shorter, but mod loaders may not apply one from a jar.
for f in sorted((VANILLA_DATA / "recipe/brewing").glob("*.json")):
    js(OUT / f"data/minecraft/recipe/brewing/{f.name}", {
        "type": "minecraft:brewing", "input": {"item": "minecraft:barrier"},
        "reagent": {"item": "minecraft:barrier"}, "output": {"id": "minecraft:barrier"}})
for tag in ("load", "tick"):
    js(OUT / f"data/minecraft/tags/function/{tag}.json", {"values": [f"alembic:{tag}"]})

# Recipe files cannot read the seed, so every candidate brews an unknown brew that
# records how it was made. identify/ turns it into the real result on pickup.
def brewing(name, in_item, in_potion, ing, **data):
    js(NS / f"recipe/{name}.json", {
        "type": "minecraft:brewing",
        "input": {"item": f"minecraft:{in_item}", "potion_contents": {"potions": f"minecraft:{in_potion}"}},
        "reagent": {"item": f"minecraft:{ing}"},
        "output": {"id": "minecraft:potion", "components": {
            "minecraft:custom_data": {"alembic": {"type": "brew", "ing": ing, **data}},
            "minecraft:custom_name": {"text": "Unknown Brew", "italic": False},
            "minecraft:potion_contents": {"custom_color": 8355711}}}})

for tier in INGREDIENTS.values():
    for ing, _, _ in tier:
        brewing(f"brew/{ing}", "potion", "awkward", ing, of="potion")
for ing, _, _ in BASES:
    brewing(f"base/{ing}", "potion", "water", ing, of="base")

# What each modifier does to each (item, potion), read from the vanilla recipes.
EFFECTS = {m: {} for m in MODIFIERS}
for f in sorted((VANILLA_DATA / "recipe/brewing").glob("*.json")):
    d = json.loads(f.read_text())
    m = next((m for m, (_, r) in MODIFIERS.items() if d["reagent"]["item"] == f"minecraft:{r}"), None)
    if m is None: continue
    src = (d["input"]["item"].split(":")[1], d["input"]["potion_contents"]["potions"].split(":")[1])
    dst = (d["output"]["id"].split(":")[1], d["output"]["components"]["minecraft:potion_contents"]["potion"].split(":")[1])
    if {src[1], dst[1]} & {"awkward", "mundane", "thick"}: continue
    EFFECTS[m][src] = dst
assert all(EFFECTS.values())
for item, potion in sorted({src for e in EFFECTS.values() for src in e}):
    for ing, _, _ in MODIFIER_POOL:
        brewing(f"modify/{item}/{potion}/{ing}", item, potion, ing, of="modifier", item=item, potion=potion)

# --- setup and seeded shuffle ---
def snbt_pool(pool): return ",".join(f'{i}:{{ing:"{i}",iname:"{n}",clue:"{c}"}}' for i, n, c in pool)
def snbt_list(pool): return "[" + ",".join(f'{{ing:"{i}",iname:"{n}",clue:"{c}"}}' for i, n, c in pool) + "]"
fn("load",
   "data modify storage alembic:data ingredients set value {" + snbt_pool(x for t in INGREDIENTS.values() for x in t) + "}",
   "data modify storage alembic:data bases set value {" + snbt_pool(BASES) + "}",
   "data modify storage alembic:data modifiers set value {" + snbt_pool(MODIFIER_POOL) + "}",
   "data modify storage alembic:data effects set value {" + ",".join(
       m + ":{" + ",".join(f'{a}_{b}:{{item:"{c}",potion:"{d}"}}' for (a, b), (c, d) in e.items()) + "}" for m, e in EFFECTS.items()) + "}",
   "data modify storage alembic:data give set value {" + ",".join(f"{p}:1b" for p in [*(p for t in POTIONS.values() for p, _, _ in t), "awkward", "sludge"]) + "}",
   "# Recipes are rolled once per world, then kept in storage.",
   "execute unless data storage alembic:recipes {version:2} run function alembic:shuffle/seeded",
   "execute unless data storage alembic:recipes base run function alembic:shuffle/extras",
   "# Last line, so seeing it means the whole function ran.",
   'tellraw @a [{text:"[Alembic] ",color:"gold"},{text:"Datapack loaded",color:"green"}]')
fn("shuffle/seeded", "# Rewinds the seeded sequence, so a world always gets the same recipes.",
   "random reset alembic:shuffle", "random reset alembic:extras", "function alembic:shuffle/start")
lines = ["# The named random sequence is derived from the world seed.",
         "data modify storage alembic:recipes version set value 2", "data modify storage alembic:recipes map set value {}", "data modify storage alembic:recipes entries set value []"]
for t, ings in INGREDIENTS.items():
    lines.append(f"data modify storage alembic:tmp {t} set value " + snbt_list(ings))
for t, pots in POTIONS.items():
    for k, (p, n, r) in enumerate((p, n, r) for p, n, _ in pots for r in range(1, RECIPES + 1)):
        lines.append(f'function alembic:shuffle/pick {{tier:"{t}",potion:"{p}",name:"{n}",n:{r},max:{len(INGREDIENTS[t]) - 1 - k}}}')
fn("shuffle/start", *lines, "data remove storage alembic:tmp t1", "data remove storage alembic:tmp t2", "data remove storage alembic:tmp t3",
   "function alembic:shuffle/extras")
fn("shuffle/pick", '$data modify storage alembic:tmp pick set value {tier:"$(tier)",potion:"$(potion)",name:"$(name)",n:$(n)}',
   "$execute store result storage alembic:tmp pick.i int 1 run random value 0..$(max) alembic:shuffle",
   "function alembic:shuffle/assign with storage alembic:tmp pick")
fn("shuffle/assign", "$data modify storage alembic:tmp entry set from storage alembic:tmp $(tier)[$(i)]",
   "$data remove storage alembic:tmp $(tier)[$(i)]",
   '$data modify storage alembic:tmp entry merge value {potion:"$(potion)",name:"$(name)",n:$(n)}',
   "data modify storage alembic:recipes entries append from storage alembic:tmp entry",
   "function alembic:shuffle/map with storage alembic:tmp entry")
fn("shuffle/map", '$data modify storage alembic:recipes map.$(ing) set value "$(potion)"')

fn("shuffle/extras", "# The awkward potion ingredient and the modifiers.",
   f"data modify storage alembic:tmp bases set value {snbt_list(BASES)}",
   f"execute store result storage alembic:tmp extra.i int 1 run random value 0..{len(BASES) - 1} alembic:extras",
   "function alembic:shuffle/base with storage alembic:tmp extra",
   f"data modify storage alembic:tmp modifiers set value {snbt_list(MODIFIER_POOL)}",
   "data modify storage alembic:recipes modifiers set value {}",
   "data modify storage alembic:recipes modifier_entries set value []",
   *[f'function alembic:shuffle/modifier {{mod:"{m}",name:"{n}",max:{len(MODIFIER_POOL) - 1 - k}}}' for k, (m, (n, _)) in enumerate(MODIFIERS.items())],
   "data remove storage alembic:tmp bases", "data remove storage alembic:tmp modifiers", "function alembic:shuffle/hints")
fn("shuffle/base", "$data modify storage alembic:recipes base set from storage alembic:tmp bases[$(i)]")
fn("shuffle/modifier", '$data modify storage alembic:tmp extra set value {mod:"$(mod)",name:"$(name)"}',
   "$execute store result storage alembic:tmp extra.i int 1 run random value 0..$(max) alembic:extras",
   "function alembic:shuffle/modifier_assign with storage alembic:tmp extra")
fn("shuffle/modifier_assign", "$data modify storage alembic:tmp entry set from storage alembic:tmp modifiers[$(i)]",
   "$data remove storage alembic:tmp modifiers[$(i)]",
   '$data modify storage alembic:tmp entry merge value {mod:"$(mod)",name:"$(name)"}',
   "data modify storage alembic:recipes modifier_entries append from storage alembic:tmp entry",
   "function alembic:shuffle/modifier_map with storage alembic:tmp entry")
fn("shuffle/modifier_map", '$data modify storage alembic:recipes modifiers.$(ing) set value "$(mod)"')
# Everything a note can reveal. The base matters most, so it is listed several times.
BASE_WEIGHT, MODIFIER_WEIGHT = 6, 2
total = sum(map(len, POTIONS.values())) * RECIPES + BASE_WEIGHT + MODIFIER_WEIGHT * len(MODIFIERS)
fn("shuffle/hints", "# Rebuilds the list notes draw from. Run after any recipe change.",
   "data modify storage alembic:recipes hints set from storage alembic:recipes entries",
   'data modify storage alembic:tmp hint set value {name:"Awkward Potion",pre:"Water bottle"}',
   "data modify storage alembic:tmp hint merge from storage alembic:recipes base",
   *["data modify storage alembic:recipes hints append from storage alembic:tmp hint"] * BASE_WEIGHT,
   *[line for k in range(len(MODIFIERS)) for line in (
       'data modify storage alembic:tmp hint set value {pre:"Any finished potion"}',
       f"data modify storage alembic:tmp hint merge from storage alembic:recipes modifier_entries[{k}]",
       *["data modify storage alembic:recipes hints append from storage alembic:tmp hint"] * MODIFIER_WEIGHT)])

# --- turning brews and notes into their real form ---
def on_item(name, trigger, cond, func):
    js(NS / f"advancement/{name}.json", {"criteria": {"c": {"trigger": trigger, "conditions": cond}},
                                         "rewards": {"function": func}})
def match(kind): return {"predicates": {"minecraft:custom_data": {"alembic": {"type": kind}}}}
on_item("got_brew", "minecraft:inventory_changed", {"items": [match("brew")]}, "alembic:identify/brews")
on_item("got_note", "minecraft:inventory_changed", {"items": [match("note")]}, "alembic:identify/notes")
on_item("drank_recall", "minecraft:consume_item", {"item": match("recall")}, "alembic:recall/drink")

slots = [(f"container.{i}", f"Inventory[{{Slot:{i}b}}]") for i in range(36)] + [("weapon.offhand", "equipment.offhand")]
for kind, base in (("brew", "potion"), ("note", "paper")):
    fn(f"identify/{kind}s", f"advancement revoke @s only alembic:got_{kind}", *[
        f'execute if items entity @s {s} minecraft:{base}[custom_data~{{alembic:{{type:"{kind}"}}}}] run function alembic:identify/{kind} {{slot:"{s}",path:"{p}"}}'
        for s, p in slots])
fn("identify/brew", '$data modify storage alembic:tmp brew set value {slot:"$(slot)",of:"potion"}',
   '$data modify storage alembic:tmp brew merge from entity @s $(path).components."minecraft:custom_data".alembic',
   "function alembic:identify/dispatch with storage alembic:tmp brew",
   "execute at @s run playsound minecraft:block.brewing_stand.brew player @s ~ ~ ~ 1 1.4")
fn("identify/dispatch", "$function alembic:identify/as_$(of) with storage alembic:tmp brew")
SLUDGED = 'run return run function alembic:potion/sludge {slot:"$(slot)"}'
fn("identify/as_potion", f"$execute unless data storage alembic:recipes map.$(ing) {SLUDGED}",
   "$data modify storage alembic:tmp brew.potion set from storage alembic:recipes map.$(ing)",
   "function alembic:identify/give with storage alembic:tmp brew")
fn("identify/give", '$function alembic:potion/$(potion) {slot:"$(slot)"}')
fn("identify/as_base", f'$execute unless data storage alembic:recipes base{{ing:"$(ing)"}} {SLUDGED}',
   f"$item replace entity @s $(slot) with {vanilla('awkward')}")
fn("identify/as_modifier", f"$execute unless data storage alembic:recipes modifiers.$(ing) {SLUDGED}",
   "$data modify storage alembic:tmp brew.mod set from storage alembic:recipes modifiers.$(ing)",
   "function alembic:identify/modify with storage alembic:tmp brew",
   "function alembic:identify/give_vanilla with storage alembic:tmp brew")
fn("identify/modify", "# A modifier that does not apply to this potion hands it back unchanged.",
   '$execute unless data storage alembic:data effects.$(mod).$(item)_$(potion) run title @s actionbar {text:"That ingredient has no effect on this potion",color:"gray"}',
   "$data modify storage alembic:tmp brew merge from storage alembic:data effects.$(mod).$(item)_$(potion)")
fn("identify/give_vanilla", '$item replace entity @s $(slot) with minecraft:$(item)[potion_contents={potion:"minecraft:$(potion)"}]')
for tier in [*POTIONS.values(), [("sludge", "", SLUDGE)]]:
    for p, _, item in tier:
        fn(f"potion/{p}", f"$item replace entity @s $(slot) with {item}")

fn("identify/note", '$data modify storage alembic:tmp note set value {slot:"$(slot)",pre:"Awkward potion"}',
   '$data modify storage alembic:tmp note.kind set from entity @s $(path).components."minecraft:custom_data".alembic.kind',
   f"execute store result storage alembic:tmp note.i int 1 run random value 0..{total - 1}",
   "function alembic:identify/note_entry with storage alembic:tmp note",
   "function alembic:identify/note_write with storage alembic:tmp note")
fn("identify/note_entry", "$data modify storage alembic:tmp note merge from storage alembic:recipes hints[$(i)]")
fn("identify/note_write", "$function alembic:note/$(kind) with storage alembic:tmp note")
def note_fn(kind, text):
    fn(f"note/{kind}", '$item replace entity @s $(slot) with minecraft:paper[max_stack_size=1,custom_name={text:"Alchemy Note: $(name)",italic:false},'
       f'lore=[{{text:"{text}",color:"gray",italic:true}}]]')
note_fn("clue", "$(pre), and $(clue)")
note_fn("recipe", "$(pre) + $(iname)")

# --- recall ---
fn("recall/drink", "advancement revoke @s only alembic:drank_recall",
   "execute unless data entity @s respawn.pos run return run function alembic:recall/refund",
   "data modify storage alembic:tmp recall set value {}",
   *[f"execute store result storage alembic:tmp recall.{a} int 1 run data get entity @s respawn.pos[{i}]" for i, a in enumerate("xyz")],
   "data modify storage alembic:tmp recall.dimension set from entity @s respawn.dimension",
   "function alembic:recall/go with storage alembic:tmp recall")
fn("recall/go", "$execute in $(dimension) positioned $(x) $(y) $(z) run tp @s ~ ~0.6 ~",
   "execute at @s run playsound minecraft:entity.player.teleport player @a ~ ~ ~")
fn("recall/refund", f"give @s {RECALL}",
   'title @s actionbar {text:"You have no respawn point to return to",color:"red"}')

# --- bottled fire: a marker rides the potion and ignites once its ride is gone ---
fn("tick", "execute as @e[type=minecraft:splash_potion,tag=!alembic.seen] at @s run function alembic:fire/thrown",
   *[f"execute if data storage alembic:settings {{block_renewable:1}} as @e[type=minecraft:{m},tag=!alembic.seen] run function alembic:no_drop" for m in ("witch", "wandering_trader")],
   "execute as @e[type=minecraft:marker,tag=alembic.fire] at @s run function alembic:fire/marker",
   "# A flame landing on existing fire is neither placed nor removed by the game, so clear it.",
   "kill @e[type=minecraft:falling_block,tag=alembic.flame,nbt={OnGround:1b}]")

fn("fire/thrown", "tag @s add alembic.seen",
   'execute unless data entity @s Item.components."minecraft:custom_data".alembic{type:"fire"} run return 0',
   'summon minecraft:marker ~ ~ ~ {Tags:["alembic.fire","alembic.new"]}',
   "ride @e[type=minecraft:marker,tag=alembic.new,limit=1,sort=nearest] mount @s",
   "tag @e[type=minecraft:marker,tag=alembic.new] remove alembic.new")
fn("fire/marker", "execute on vehicle run return 0", "function alembic:fire/burst", "kill @s")
# Five blocks light at once in a plus shape. Eight more are tossed up, one per compass
# direction so they spread out, each with its own random speed.
INSTANT = [(0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)]
SPEED = {-1: "-120..-40", 0: "-40..40", 1: "40..120"}  # thousandths of a block per tick
RISE = "260..460"
fn("fire/burst", "playsound minecraft:item.firecharge.use player @a ~ ~ ~ 1 0.8",
   "particle minecraft:flame ~ ~0.4 ~ 0.4 0.2 0.4 0.08 30", "particle minecraft:lava ~ ~0.3 ~ 0.3 0.1 0.3 0 8",
   "# HurtTime only exists on living entities, so dropped items are spared.",
   "execute as @e[distance=..2] if data entity @s HurtTime run function alembic:fire/burn",
   *[f"execute positioned ~{x} ~{y} ~{z} if block ~ ~ ~ #minecraft:air unless block ~ ~-1 ~ #minecraft:air run setblock ~ ~ ~ minecraft:fire"
     for x, z in INSTANT for y in (-1, 0, 1)],
   *[f'function alembic:fire/toss {{x:"{SPEED[x]}",z:"{SPEED[z]}"}}' for x in (-1, 0, 1) for z in (-1, 0, 1) if x or z])
fn("fire/toss", *[f"${line}" if "$(" in line else line for line in (
       "execute store result storage alembic:tmp toss.x double 0.001 run random value $(x)",
       f"execute store result storage alembic:tmp toss.y double 0.001 run random value {RISE}",
       "execute store result storage alembic:tmp toss.z double 0.001 run random value $(z)")],
   "function alembic:fire/summon with storage alembic:tmp toss")
fn("fire/summon", '$summon minecraft:falling_block ~ ~0.3 ~ {BlockState:"minecraft:fire",Time:1,DropItem:0b,Tags:["alembic.flame"],Motion:[$(x)d,$(y)d,$(z)d]}')
fn("fire/burn", "# Players cannot have their data changed; the damage and landing fire cover them.",
   "execute unless entity @s[type=minecraft:player] run data modify entity @s Fire set value 100s",
   "damage @s 8 minecraft:in_fire")

# --- admin: /function needs gamemaster permission, so these are operator only ---
def text(t, **kw): return json.dumps({"text": t, **kw}, ensure_ascii=False)
def store(path, **kw): return json.dumps({"storage": "alembic:recipes", "nbt": path, **kw})
def button(label, action, command, hover):
    return text(label, color="yellow", click_event={"action": action, "command": command},
                hover_event={"action": "show_text", "value": hover})
def say(*parts): return "tellraw @s [" + ",".join(['""', *parts]) + "]"
def fail(t): return "run return run tellraw @s " + text(t, color="red")
RUN, SUGGEST = "run_command", "suggest_command"
F = "/function alembic:admin/"

fn("admin/help", say(text("Alembic admin", color="gold", bold=True)),
   say(button("[recipes]", RUN, F + "recipes", "Show"), text(" list every potion's recipe")),
   say(button("[ingredients]", RUN, F + "ingredients", "Show"), text(" list every ingredient, duds included")),
   say(button("[potion]", SUGGEST, F + 'potion {potion:"healing"}', "Fill in"), text(" which ingredients make a potion")),
   say(button("[ingredient]", SUGGEST, F + 'ingredient {ing:"sugar"}', "Fill in"), text(" what an ingredient makes")),
   say(button("[set]", SUGGEST, F + 'set {potion:"healing",n:1,ing:"sugar"}', "Fill in"), text(" change recipe 1 or 2 of a potion; swaps if the ingredient is taken")),
   say(button("[set_base]", SUGGEST, F + 'set_base {ing:"nether_wart"}', "Fill in"), text(" change what makes awkward potions")),
   say(button("[set_modifier]", SUGGEST, F + 'set_modifier {mod:"long",ing:"redstone"}', "Fill in"), text(" change a modifier: long, strong, splash, lingering")),
   say(button("[give]", RUN, F + "give_menu", "Pick a potion"), text(" get any potion")),
   say(button("[hint]", RUN, F + "hint", "Get one"), text(" get a random note with a clue")),
   say(button("[hint_recipe]", RUN, F + "hint_recipe", "Get one"), text(" get a random note naming the ingredient")),
   say(button("[reroll]", SUGGEST, F + "reroll", "Fill in"), text(" replace all recipes with new random ones")),
   say(button("[restore]", SUGGEST, F + "restore", "Fill in"), text(" go back to the recipes given by the world seed")),
   say(button("[toggle renewable]", RUN, F + "toggle_renewable", "Toggle"), text(" allow or remove renewable vanilla potions")),
   "execute if data storage alembic:settings {block_renewable:1} run " + say(text("Renewable vanilla potions are removed", color="gray")),
   "execute unless data storage alembic:settings {block_renewable:1} run " + say(text("Renewable vanilla potions are allowed (default)", color="gray")))

flat = [p for pots in POTIONS.values() for p, _, _ in pots]
lines, k = [say(text("Recipes in this world", color="gold", bold=True)),
            say(text("Water bottle + ", color="gray"), store("base.iname", color="green"), text(" = awkward potion "),
                button("[change]", SUGGEST, F + 'set_base {ing:""}', "base")),
            say(text("Awkward potion + ...", color="gray"))], 0
for n, pots in enumerate(POTIONS.values(), 1):
    lines.append(say(text(f"Tier {n}", color="aqua")))
    for p, _, _ in pots:
        parts = [store(f"entries[{k}].name"), text(":", color="gray")]
        for r in range(1, RECIPES + 1):
            parts += [text(" "), store(f"entries[{k}].iname", color="green"), text(" "),
                      button("[change]", SUGGEST, F + f'set {{potion:"{p}",n:{r},ing:""}}', f"{p}, recipe {r}")]
            k += 1
        lines.append(say(*parts))
lines.append(say(text("Finished potion + ...", color="gray")))
for j, m in enumerate(MODIFIERS):
    lines.append(say(store(f"modifier_entries[{j}].name"), text(": ", color="gray"), store(f"modifier_entries[{j}].iname", color="green"), text(" "),
                     button("[change]", SUGGEST, F + f'set_modifier {{mod:"{m}",ing:""}}', m)))
fn("admin/recipes", *lines)

lines = [say(text("Ingredients in this world", color="gold", bold=True))]
for n, ings in enumerate(INGREDIENTS.values(), 1):
    lines.append(say(text(f"Tier {n}", color="aqua")))
    for i, name, _ in ings:
        lines.append(f"execute if data storage alembic:recipes map.{i} run " + say(text(f"{i}: "), store(f"map.{i}", color="green")))
        lines.append(f"execute unless data storage alembic:recipes map.{i} run " + say(text(f"{i}: "), text("unused", color="dark_gray")))
lines.append(say(text("Awkward potion candidates", color="aqua")))
for i, _, _ in BASES:
    lines.append(f'execute if data storage alembic:recipes base{{ing:"{i}"}} run ' + say(text(f"{i}: "), text("used", color="green")))
    lines.append(f'execute unless data storage alembic:recipes base{{ing:"{i}"}} run ' + say(text(f"{i}: "), text("unused", color="dark_gray")))
lines.append(say(text("Modifier candidates", color="aqua")))
for i, _, _ in MODIFIER_POOL:
    lines.append(f"execute if data storage alembic:recipes modifiers.{i} run " + say(text(f"{i}: "), store(f"modifiers.{i}", color="green")))
    lines.append(f"execute unless data storage alembic:recipes modifiers.{i} run " + say(text(f"{i}: "), text("unused", color="dark_gray")))
fn("admin/ingredients", *lines)

NO_POTION = '$execute unless data storage alembic:recipes entries[{potion:"$(potion)"}] ' + fail("Unknown potion: $(potion). See alembic:admin/recipes")
NO_ING = '$execute unless data storage alembic:data ingredients."$(ing)" ' + fail("Unknown ingredient: $(ing). See alembic:admin/ingredients")
fn("admin/potion", "# {potion}", NO_POTION,
   "$" + say(text("$(potion):", color="gray"), *[
       x for r in range(1, RECIPES + 1) for x in (text(f" {r}. "), store(f'entries[{{potion:"$(potion)",n:{r}}}].ing', color="green"))]))
UNUSED = say(text("$(ing): ", color="gray"), text("unused, brews sludge", color="dark_gray"))
fn("admin/ingredient", "# {ing}",
   '$execute if data storage alembic:recipes base{ing:"$(ing)"} run return run ' + say(text("$(ing): ", color="gray"), text("makes awkward potions", color="green")),
   '$execute if data storage alembic:data bases."$(ing)" run return run ' + UNUSED,
   '$execute if data storage alembic:recipes modifiers."$(ing)" run return run ' + say(text("$(ing): modifier, ", color="gray"), store('modifiers."$(ing)"', color="green")),
   '$execute if data storage alembic:data modifiers."$(ing)" run return run ' + UNUSED, NO_ING,
   '$execute unless data storage alembic:recipes map."$(ing)" run return run ' + UNUSED,
   "$" + say(text("$(ing): ", color="gray"), store('map."$(ing)"', color="green")))
fn("admin/set", "# {potion, n, ing}. n is the potion's recipe number. If ing is already in use, the two recipes swap ingredients.",
   '$execute unless data storage alembic:recipes entries[{potion:"$(potion)",n:$(n)}] ' + fail("No recipe $(n) for potion $(potion). See alembic:admin/recipes"), NO_ING,
   '$execute if data storage alembic:recipes entries[{potion:"$(potion)",ing:"$(ing)"}] ' + fail("$(ing) already makes $(potion)"),
   '$data modify storage alembic:tmp set set value {potion:"$(potion)",n:$(n),ing:"$(ing)"}',
   '$data modify storage alembic:tmp set.old set from storage alembic:recipes entries[{potion:"$(potion)",n:$(n)}].ing',
   '$data modify storage alembic:tmp set.other set from storage alembic:recipes map."$(ing)"',
   "function alembic:admin/internal/free with storage alembic:tmp set",
   "execute if data storage alembic:tmp set.other run function alembic:admin/internal/swap with storage alembic:tmp set",
   "function alembic:admin/internal/assign with storage alembic:tmp set", "function alembic:shuffle/hints",
   "$" + say(text("$(potion) recipe $(n) now uses $(ing)", color="green")))
fn("admin/internal/free", "$data remove storage alembic:recipes map.$(old)")
fn("admin/internal/swap", '$data modify storage alembic:recipes entries[{ing:"$(ing)"}] merge from storage alembic:data ingredients.$(old)',
   '$data modify storage alembic:recipes map.$(old) set value "$(other)"',
   "$" + say(text("$(other) now uses $(old) instead of $(ing)", color="yellow")))
fn("admin/internal/assign",
   '$data modify storage alembic:recipes entries[{potion:"$(potion)",n:$(n)}] merge from storage alembic:data ingredients.$(ing)',
   '$data modify storage alembic:recipes map.$(ing) set value "$(potion)"')
fn("admin/set_base", "# {ing}", '$execute unless data storage alembic:data bases."$(ing)" ' + fail("$(ing) is not an awkward potion candidate. See alembic:admin/ingredients"),
   '$data modify storage alembic:recipes base set from storage alembic:data bases."$(ing)"', "function alembic:shuffle/hints",
   "$" + say(text("Awkward potions are now made with $(ing)", color="green")))
fn("admin/set_modifier", "# {mod, ing}. mod is long, strong, splash or lingering. Swaps if ing is already in use.",
   '$execute unless data storage alembic:recipes modifier_entries[{mod:"$(mod)"}] ' + fail("Unknown modifier: $(mod). Use long, strong, splash or lingering"),
   '$execute unless data storage alembic:data modifiers."$(ing)" ' + fail("$(ing) is not a modifier candidate. See alembic:admin/ingredients"),
   '$execute if data storage alembic:recipes modifier_entries[{mod:"$(mod)",ing:"$(ing)"}] ' + fail("$(ing) is already the $(mod) modifier"),
   '$data modify storage alembic:tmp set set value {mod:"$(mod)",ing:"$(ing)"}',
   '$data modify storage alembic:tmp set.old set from storage alembic:recipes modifier_entries[{mod:"$(mod)"}].ing',
   '$data modify storage alembic:tmp set.other set from storage alembic:recipes modifiers."$(ing)"',
   "function alembic:admin/internal/modifier_free with storage alembic:tmp set",
   "execute if data storage alembic:tmp set.other run function alembic:admin/internal/modifier_swap with storage alembic:tmp set",
   "function alembic:admin/internal/modifier_assign with storage alembic:tmp set", "function alembic:shuffle/hints",
   "$" + say(text("The $(mod) modifier is now $(ing)", color="green")))
fn("admin/internal/modifier_free", "$data remove storage alembic:recipes modifiers.$(old)")
fn("admin/internal/modifier_swap", '$function alembic:admin/internal/modifier_assign {mod:"$(other)",ing:"$(old)"}',
   "$" + say(text("The $(other) modifier is now $(old)", color="yellow")))
fn("admin/internal/modifier_assign",
   '$data modify storage alembic:recipes modifier_entries[{mod:"$(mod)"}] merge from storage alembic:data modifiers.$(ing)',
   '$data modify storage alembic:recipes modifiers.$(ing) set value "$(mod)"')
GIVE = {**{f"Tier {n}": pots for n, pots in enumerate(POTIONS.values(), 1)},
        "Other": [("awkward", "Awkward", vanilla("awkward")), ("sludge", "Murky Sludge", SLUDGE)]}
fn("admin/give", "# {potion}", '$execute unless data storage alembic:data give."$(potion)" ' + fail("Unknown potion: $(potion). See alembic:admin/give_menu"),
   "$function alembic:admin/internal/give/$(potion)")
fn("admin/give_menu", say(text("Click a potion to get it", color="gold", bold=True)),
   *[say(text(f"{group}: ", color="aqua"), *[button(f"[{n}] ", RUN, F + f'give {{potion:"{p}"}}', p) for p, n, _ in pots]) for group, pots in GIVE.items()])
for pots in GIVE.values():
    for p, _, item in pots:
        fn(f"admin/internal/give/{p}", f"give @s {item}")
for name, kind in (("hint", "clue"), ("hint_recipe", "recipe")):
    fn(f"admin/{name}", "# Gives an unread note; it fills itself in like one from a chest.",
       f'give @s minecraft:paper[max_stack_size=1,custom_name={{text:"Torn Alchemy Note",italic:false}},custom_data={{alembic:{{type:"note",kind:"{kind}"}}}}]')
fn("admin/reroll", "function alembic:shuffle/start", say(text("All recipes rerolled. Existing notes may now be wrong.", color="yellow")))
fn("admin/restore", "function alembic:shuffle/seeded", say(text("Recipes restored to the world seed's own.", color="green")))

# --- optional removal of renewable vanilla potions, off by default ---
# alembic:settings block_renewable is 1 when on; missing or 0 means vanilla behaviour.
ALLOWED = {"type": "minecraft:int_value_check", "test": 0,
           "value": {"type": "minecraft:storage", "storage": "alembic:settings", "path": "block_renewable"}}
POTION_ITEMS = {"minecraft:potion", "minecraft:splash_potion", "minecraft:lingering_potion"}
def gives_potion(e):
    m = e.get("modifier", [])
    m = m if isinstance(m, list) else [m]
    return e.get("name") in POTION_ITEMS and any(
        isinstance(f, dict) and f.get("type") == "minecraft:set_potion" and f["id"] != "minecraft:water" for f in m)
for table in ("gameplay/piglin_bartering", "spawners/trial_chamber/consumables", "spawners/ominous/trial_chamber/consumables"):
    d = json.loads((VANILLA / f"{table}.json").read_text())
    found = [e for p in d["pools"] for e in p["entries"] if gives_potion(e)]
    assert found and not any("condition" in e for e in found), table
    for e in found: e["condition"] = ALLOWED
    js(OUT / f"data/minecraft/loot_table/{table}.json", d)
trade = "villager_trade/wandering_trader/emerald_long_invisibility_potion.json"
d = json.loads((VANILLA_DATA / trade).read_text())
assert "merchant_predicate" not in d
js(OUT / "data/minecraft" / trade, {**d, "merchant_predicate": ALLOWED})
# Both drink potions from the main hand and could drop them when killed.
fn("no_drop", "tag @s add alembic.seen", "data modify entity @s drop_chances.mainhand set value 0.0f")
ON = "if data storage alembic:settings {block_renewable:1}"
fn("admin/toggle_renewable", f"execute {ON} run return run function alembic:admin/internal/renewable_on",
   "data modify storage alembic:settings block_renewable set value 1",
   say(text("Renewable vanilla potions: removed", color="yellow")))
fn("admin/internal/renewable_on", "data modify storage alembic:settings block_renewable set value 0",
   say(text("Renewable vanilla potions: allowed (default)", color="green")))

# --- notes in chests ---
for table, (w, empty, kind) in CHESTS.items():
    d = json.loads((VANILLA / f"chests/{table}.json").read_text())
    entries = [{"type": "minecraft:item", "name": "minecraft:paper", "weight": w,
                "modifier": {"type": "minecraft:set_components", "components": note(kind)}}]
    if empty: entries.append({"type": "minecraft:empty", "weight": empty})
    d["pools"].append({"rolls": 1, "entries": entries})
    js(OUT / f"data/minecraft/loot_table/chests/{table}.json", d)

# --- notes from witches ---
d = json.loads((VANILLA / "entities/witch.json").read_text())
d["pools"].append({"rolls": 1,
    "condition": {"type": "minecraft:all_of", "terms": [{"type": "minecraft:killed_by_player"}, {"type": "minecraft:random_chance", "chance": 0.1}]},
    "entries": [{"type": "minecraft:item", "name": "minecraft:paper", "weight": w,
                 "modifier": {"type": "minecraft:set_components", "components": note(kind)}} for kind, w in (("clue", 3), ("recipe", 1))]})
js(OUT / "data/minecraft/loot_table/entities/witch.json", d)

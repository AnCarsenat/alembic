# The named random sequence is derived from the world seed.
data modify storage alembic:recipes version set value 2
data modify storage alembic:recipes map set value {}
data modify storage alembic:recipes entries set value []
data modify storage alembic:tmp t1 set value [{ing:"sugar",iname:"Sugar",clue:"something sweet, pressed from a cane"},{ing:"spider_eye",iname:"Spider Eye",clue:"something that once watched you in the dark"},{ing:"apple",iname:"Apple",clue:"something that falls from oak leaves"},{ing:"brown_mushroom",iname:"Brown Mushroom",clue:"something drab that shuns the light"},{ing:"red_mushroom",iname:"Red Mushroom",clue:"something spotted that shuns the light"},{ing:"kelp",iname:"Kelp",clue:"something that sways beneath the waves"},{ing:"honeycomb",iname:"Honeycomb",clue:"something built by a swarm"},{ing:"feather",iname:"Feather",clue:"something light, shed by a bird"},{ing:"bone_meal",iname:"Bone Meal",clue:"something ground from the dead"},{ing:"sweet_berries",iname:"Sweet Berries",clue:"something guarded by thorns in the cold"},{ing:"cocoa_beans",iname:"Cocoa Beans",clue:"something that clings to jungle trees"},{ing:"ink_sac",iname:"Ink Sac",clue:"something dark from a swimmer"},{ing:"clay_ball",iname:"Clay Ball",clue:"something soft from a riverbed"},{ing:"beetroot",iname:"Beetroot",clue:"something red pulled from tilled soil"},{ing:"rotten_flesh",iname:"Rotten Flesh",clue:"something the undead leave behind"},{ing:"string",iname:"String",clue:"something spun by eight legs"},{ing:"cactus",iname:"Cactus",clue:"something that stings in the sand"},{ing:"lily_pad",iname:"Lily Pad",clue:"something that floats on still water"},{ing:"wheat_seeds",iname:"Wheat Seeds",clue:"something hidden in tall grass"},{ing:"flint",iname:"Flint",clue:"something sharp found in gravel"}]
data modify storage alembic:tmp t2 set value [{ing:"golden_carrot",iname:"Golden Carrot",clue:"a gilded root"},{ing:"glistering_melon_slice",iname:"Glistering Melon Slice",clue:"a gilded fruit"},{ing:"magma_cream",iname:"Magma Cream",clue:"something slimy that burns"},{ing:"pufferfish",iname:"Pufferfish",clue:"a swimmer best left uneaten"},{ing:"rabbit_foot",iname:"Rabbit's Foot",clue:"a charm unlucky for its first owner"},{ing:"phantom_membrane",iname:"Phantom Membrane",clue:"a gift from sleepless nights"},{ing:"slime_ball",iname:"Slimeball",clue:"something that bounces in the swamp"},{ing:"cobweb",iname:"Cobweb",clue:"something sticky, taken whole"},{ing:"glow_ink_sac",iname:"Glow Ink Sac",clue:"a light from a deep swimmer"},{ing:"amethyst_shard",iname:"Amethyst Shard",clue:"something that sings inside a geode"},{ing:"blaze_powder",iname:"Blaze Powder",clue:"dust of a burning guardian"},{ing:"quartz",iname:"Nether Quartz",clue:"a pale crystal from a red land"},{ing:"crimson_fungus",iname:"Crimson Fungus",clue:"a red growth from another world"},{ing:"warped_fungus",iname:"Warped Fungus",clue:"a blue growth that hoglins fear"},{ing:"prismarine_crystals",iname:"Prismarine Crystals",clue:"a glimmer from a drowned monument"},{ing:"glow_berries",iname:"Glow Berries",clue:"a fruit that lights the caves"},{ing:"lapis_lazuli",iname:"Lapis Lazuli",clue:"a blue stone loved by enchanters"},{ing:"ghast_tear",iname:"Ghast Tear",clue:"the sorrow of a floating giant"},{ing:"sea_pickle",iname:"Sea Pickle",clue:"a small lamp on a warm reef"},{ing:"twisting_vines",iname:"Twisting Vines",clue:"a vine that climbs in a blue forest"},{ing:"weeping_vines",iname:"Weeping Vines",clue:"a vine that hangs in a red forest"},{ing:"soul_sand",iname:"Soul Sand",clue:"ground that holds on to your feet"},{ing:"gold_nugget",iname:"Gold Nugget",clue:"a crumb of what piglins love"},{ing:"poisonous_potato",iname:"Poisonous Potato",clue:"a harvest gone wrong"},{ing:"crying_obsidian",iname:"Crying Obsidian",clue:"a dark stone that weeps"},{ing:"spore_blossom",iname:"Spore Blossom",clue:"a flower on the roof of a lush cave"}]
data modify storage alembic:tmp t3 set value [{ing:"breeze_rod",iname:"Breeze Rod",clue:"the heart of a trial wind"},{ing:"turtle_scute",iname:"Turtle Scute",clue:"something outgrown on a beach"},{ing:"echo_shard",iname:"Echo Shard",clue:"a fragment from a silent city"},{ing:"shulker_shell",iname:"Shulker Shell",clue:"armor from a city at the end"},{ing:"chorus_fruit",iname:"Chorus Fruit",clue:"a fruit that never stays put"},{ing:"ender_pearl",iname:"Ender Pearl",clue:"the eye of a tall wanderer"},{ing:"wither_rose",iname:"Wither Rose",clue:"a flower grown from death"},{ing:"nautilus_shell",iname:"Nautilus Shell",clue:"a spiral treasure of the drowned"},{ing:"netherite_scrap",iname:"Netherite Scrap",clue:"a scrap of ancient debris"},{ing:"torchflower",iname:"Torchflower",clue:"a bloom from a seed sniffed out of the past"},{ing:"popped_chorus_fruit",iname:"Popped Chorus Fruit",clue:"a restless fruit, tamed by fire"},{ing:"disc_fragment_5",iname:"Disc Fragment",clue:"a broken song from a silent city"}]
function alembic:shuffle/pick {tier:"t1",potion:"swiftness",name:"Swiftness",n:1,max:19}
function alembic:shuffle/pick {tier:"t1",potion:"swiftness",name:"Swiftness",n:2,max:18}
function alembic:shuffle/pick {tier:"t1",potion:"slowness",name:"Slowness",n:1,max:17}
function alembic:shuffle/pick {tier:"t1",potion:"slowness",name:"Slowness",n:2,max:16}
function alembic:shuffle/pick {tier:"t1",potion:"leaping",name:"Leaping",n:1,max:15}
function alembic:shuffle/pick {tier:"t1",potion:"leaping",name:"Leaping",n:2,max:14}
function alembic:shuffle/pick {tier:"t1",potion:"poison",name:"Poison",n:1,max:13}
function alembic:shuffle/pick {tier:"t1",potion:"poison",name:"Poison",n:2,max:12}
function alembic:shuffle/pick {tier:"t1",potion:"weakness",name:"Weakness",n:1,max:11}
function alembic:shuffle/pick {tier:"t1",potion:"weakness",name:"Weakness",n:2,max:10}
function alembic:shuffle/pick {tier:"t1",potion:"night_vision",name:"Night Vision",n:1,max:9}
function alembic:shuffle/pick {tier:"t1",potion:"night_vision",name:"Night Vision",n:2,max:8}
function alembic:shuffle/pick {tier:"t1",potion:"healing",name:"Healing",n:1,max:7}
function alembic:shuffle/pick {tier:"t1",potion:"healing",name:"Healing",n:2,max:6}
function alembic:shuffle/pick {tier:"t1",potion:"water_breathing",name:"Water Breathing",n:1,max:5}
function alembic:shuffle/pick {tier:"t1",potion:"water_breathing",name:"Water Breathing",n:2,max:4}
function alembic:shuffle/pick {tier:"t2",potion:"harming",name:"Harming",n:1,max:25}
function alembic:shuffle/pick {tier:"t2",potion:"harming",name:"Harming",n:2,max:24}
function alembic:shuffle/pick {tier:"t2",potion:"fire_resistance",name:"Fire Resistance",n:1,max:23}
function alembic:shuffle/pick {tier:"t2",potion:"fire_resistance",name:"Fire Resistance",n:2,max:22}
function alembic:shuffle/pick {tier:"t2",potion:"strength",name:"Strength",n:1,max:21}
function alembic:shuffle/pick {tier:"t2",potion:"strength",name:"Strength",n:2,max:20}
function alembic:shuffle/pick {tier:"t2",potion:"invisibility",name:"Invisibility",n:1,max:19}
function alembic:shuffle/pick {tier:"t2",potion:"invisibility",name:"Invisibility",n:2,max:18}
function alembic:shuffle/pick {tier:"t2",potion:"slow_falling",name:"Slow Falling",n:1,max:17}
function alembic:shuffle/pick {tier:"t2",potion:"slow_falling",name:"Slow Falling",n:2,max:16}
function alembic:shuffle/pick {tier:"t2",potion:"regeneration",name:"Regeneration",n:1,max:15}
function alembic:shuffle/pick {tier:"t2",potion:"regeneration",name:"Regeneration",n:2,max:14}
function alembic:shuffle/pick {tier:"t2",potion:"wind_charged",name:"Wind Charging",n:1,max:13}
function alembic:shuffle/pick {tier:"t2",potion:"wind_charged",name:"Wind Charging",n:2,max:12}
function alembic:shuffle/pick {tier:"t2",potion:"oozing",name:"Oozing",n:1,max:11}
function alembic:shuffle/pick {tier:"t2",potion:"oozing",name:"Oozing",n:2,max:10}
function alembic:shuffle/pick {tier:"t2",potion:"weaving",name:"Weaving",n:1,max:9}
function alembic:shuffle/pick {tier:"t2",potion:"weaving",name:"Weaving",n:2,max:8}
function alembic:shuffle/pick {tier:"t2",potion:"infested",name:"Infestation",n:1,max:7}
function alembic:shuffle/pick {tier:"t2",potion:"infested",name:"Infestation",n:2,max:6}
function alembic:shuffle/pick {tier:"t2",potion:"freezing",name:"Freezing",n:1,max:5}
function alembic:shuffle/pick {tier:"t2",potion:"freezing",name:"Freezing",n:2,max:4}
function alembic:shuffle/pick {tier:"t3",potion:"turtle_master",name:"the Turtle Master",n:1,max:11}
function alembic:shuffle/pick {tier:"t3",potion:"turtle_master",name:"the Turtle Master",n:2,max:10}
function alembic:shuffle/pick {tier:"t3",potion:"strength_3",name:"Strength III",n:1,max:9}
function alembic:shuffle/pick {tier:"t3",potion:"strength_3",name:"Strength III",n:2,max:8}
function alembic:shuffle/pick {tier:"t3",potion:"recall",name:"Recall",n:1,max:7}
function alembic:shuffle/pick {tier:"t3",potion:"recall",name:"Recall",n:2,max:6}
function alembic:shuffle/pick {tier:"t3",potion:"fire",name:"Bottled Fire",n:1,max:5}
function alembic:shuffle/pick {tier:"t3",potion:"fire",name:"Bottled Fire",n:2,max:4}
data remove storage alembic:tmp t1
data remove storage alembic:tmp t2
data remove storage alembic:tmp t3
function alembic:shuffle/extras

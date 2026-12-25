# The awkward potion ingredient and the modifiers.
data modify storage alembic:tmp bases set value [{ing:"nether_wart",iname:"Nether Wart",clue:"a growth farmed in the fortress"},{ing:"charcoal",iname:"Charcoal",clue:"wood that went through the fire"},{ing:"snowball",iname:"Snowball",clue:"a handful of winter"},{ing:"vine",iname:"Vines",clue:"something green that climbs jungle walls"},{ing:"moss_block",iname:"Moss Block",clue:"the soft floor of a lush cave"},{ing:"pointed_dripstone",iname:"Pointed Dripstone",clue:"a stone tooth that grows drop by drop"},{ing:"pumpkin",iname:"Pumpkin",clue:"a round face waiting to be carved"},{ing:"leather",iname:"Leather",clue:"the hide of a grazing beast"}]
execute store result storage alembic:tmp extra.i int 1 run random value 0..7 alembic:extras
function alembic:shuffle/base with storage alembic:tmp extra
data modify storage alembic:tmp modifiers set value [{ing:"redstone",iname:"Redstone Dust",clue:"a red dust that carries power"},{ing:"glowstone_dust",iname:"Glowstone Dust",clue:"a dust of light from a red ceiling"},{ing:"gunpowder",iname:"Gunpowder",clue:"what is left of a silent stalker"},{ing:"dragon_breath",iname:"Dragon's Breath",clue:"the bottled breath of the End's ruler"},{ing:"fermented_spider_eye",iname:"Fermented Spider Eye",clue:"an eye left to spoil with sugar"},{ing:"copper_ingot",iname:"Copper Ingot",clue:"a metal that turns green with age"},{ing:"resin_clump",iname:"Resin Clump",clue:"the blood of a pale wood"},{ing:"emerald",iname:"Emerald",clue:"what villagers want most"}]
data modify storage alembic:recipes modifiers set value {}
data modify storage alembic:recipes modifier_entries set value []
function alembic:shuffle/modifier {mod:"long",name:"Longer Potions",max:7}
function alembic:shuffle/modifier {mod:"strong",name:"Stronger Potions",max:6}
function alembic:shuffle/modifier {mod:"splash",name:"Splash Potions",max:5}
function alembic:shuffle/modifier {mod:"lingering",name:"Lingering Potions",max:4}
data remove storage alembic:tmp bases
data remove storage alembic:tmp modifiers
function alembic:shuffle/hints

playsound minecraft:item.firecharge.use player @a ~ ~ ~ 1 0.8
particle minecraft:flame ~ ~0.4 ~ 0.4 0.2 0.4 0.08 30
particle minecraft:lava ~ ~0.3 ~ 0.3 0.1 0.3 0 8
# HurtTime only exists on living entities, so dropped items are spared.
execute as @e[distance=..2] if data entity @s HurtTime run function alembic:fire/burn
execute positioned ~0 ~-1 ~0 if block ~ ~ ~ #minecraft:air unless block ~ ~-1 ~ #minecraft:air run setblock ~ ~ ~ minecraft:fire
execute positioned ~0 ~0 ~0 if block ~ ~ ~ #minecraft:air unless block ~ ~-1 ~ #minecraft:air run setblock ~ ~ ~ minecraft:fire
execute positioned ~0 ~1 ~0 if block ~ ~ ~ #minecraft:air unless block ~ ~-1 ~ #minecraft:air run setblock ~ ~ ~ minecraft:fire
execute positioned ~1 ~-1 ~0 if block ~ ~ ~ #minecraft:air unless block ~ ~-1 ~ #minecraft:air run setblock ~ ~ ~ minecraft:fire
execute positioned ~1 ~0 ~0 if block ~ ~ ~ #minecraft:air unless block ~ ~-1 ~ #minecraft:air run setblock ~ ~ ~ minecraft:fire
execute positioned ~1 ~1 ~0 if block ~ ~ ~ #minecraft:air unless block ~ ~-1 ~ #minecraft:air run setblock ~ ~ ~ minecraft:fire
execute positioned ~-1 ~-1 ~0 if block ~ ~ ~ #minecraft:air unless block ~ ~-1 ~ #minecraft:air run setblock ~ ~ ~ minecraft:fire
execute positioned ~-1 ~0 ~0 if block ~ ~ ~ #minecraft:air unless block ~ ~-1 ~ #minecraft:air run setblock ~ ~ ~ minecraft:fire
execute positioned ~-1 ~1 ~0 if block ~ ~ ~ #minecraft:air unless block ~ ~-1 ~ #minecraft:air run setblock ~ ~ ~ minecraft:fire
execute positioned ~0 ~-1 ~1 if block ~ ~ ~ #minecraft:air unless block ~ ~-1 ~ #minecraft:air run setblock ~ ~ ~ minecraft:fire
execute positioned ~0 ~0 ~1 if block ~ ~ ~ #minecraft:air unless block ~ ~-1 ~ #minecraft:air run setblock ~ ~ ~ minecraft:fire
execute positioned ~0 ~1 ~1 if block ~ ~ ~ #minecraft:air unless block ~ ~-1 ~ #minecraft:air run setblock ~ ~ ~ minecraft:fire
execute positioned ~0 ~-1 ~-1 if block ~ ~ ~ #minecraft:air unless block ~ ~-1 ~ #minecraft:air run setblock ~ ~ ~ minecraft:fire
execute positioned ~0 ~0 ~-1 if block ~ ~ ~ #minecraft:air unless block ~ ~-1 ~ #minecraft:air run setblock ~ ~ ~ minecraft:fire
execute positioned ~0 ~1 ~-1 if block ~ ~ ~ #minecraft:air unless block ~ ~-1 ~ #minecraft:air run setblock ~ ~ ~ minecraft:fire
function alembic:fire/toss {x:"-120..-40",z:"-120..-40"}
function alembic:fire/toss {x:"-120..-40",z:"-40..40"}
function alembic:fire/toss {x:"-120..-40",z:"40..120"}
function alembic:fire/toss {x:"-40..40",z:"-120..-40"}
function alembic:fire/toss {x:"-40..40",z:"40..120"}
function alembic:fire/toss {x:"40..120",z:"-120..-40"}
function alembic:fire/toss {x:"40..120",z:"-40..40"}
function alembic:fire/toss {x:"40..120",z:"40..120"}

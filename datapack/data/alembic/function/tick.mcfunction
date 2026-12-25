execute as @e[type=minecraft:splash_potion,tag=!alembic.seen] at @s run function alembic:fire/thrown
execute if data storage alembic:settings {block_renewable:1} as @e[type=minecraft:witch,tag=!alembic.seen] run function alembic:no_drop
execute if data storage alembic:settings {block_renewable:1} as @e[type=minecraft:wandering_trader,tag=!alembic.seen] run function alembic:no_drop
execute as @e[type=minecraft:marker,tag=alembic.fire] at @s run function alembic:fire/marker
# A flame landing on existing fire is neither placed nor removed by the game, so clear it.
kill @e[type=minecraft:falling_block,tag=alembic.flame,nbt={OnGround:1b}]

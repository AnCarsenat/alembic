tag @s add alembic.seen
execute unless data entity @s Item.components."minecraft:custom_data".alembic{type:"fire"} run return 0
summon minecraft:marker ~ ~ ~ {Tags:["alembic.fire","alembic.new"]}
ride @e[type=minecraft:marker,tag=alembic.new,limit=1,sort=nearest] mount @s
tag @e[type=minecraft:marker,tag=alembic.new] remove alembic.new

advancement revoke @s only alembic:drank_recall
execute unless data entity @s respawn.pos run return run function alembic:recall/refund
data modify storage alembic:tmp recall set value {}
execute store result storage alembic:tmp recall.x int 1 run data get entity @s respawn.pos[0]
execute store result storage alembic:tmp recall.y int 1 run data get entity @s respawn.pos[1]
execute store result storage alembic:tmp recall.z int 1 run data get entity @s respawn.pos[2]
data modify storage alembic:tmp recall.dimension set from entity @s respawn.dimension
function alembic:recall/go with storage alembic:tmp recall

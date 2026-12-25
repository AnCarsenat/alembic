$data modify storage alembic:tmp brew set value {slot:"$(slot)",of:"potion"}
$data modify storage alembic:tmp brew merge from entity @s $(path).components."minecraft:custom_data".alembic
function alembic:identify/dispatch with storage alembic:tmp brew
execute at @s run playsound minecraft:block.brewing_stand.brew player @s ~ ~ ~ 1 1.4

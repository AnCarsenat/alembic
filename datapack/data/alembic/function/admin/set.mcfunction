# {potion, n, ing}. n is the potion's recipe number. If ing is already in use, the two recipes swap ingredients.
$execute unless data storage alembic:recipes entries[{potion:"$(potion)",n:$(n)}] run return run tellraw @s {"text": "No recipe $(n) for potion $(potion). See alembic:admin/recipes", "color": "red"}
$execute unless data storage alembic:data ingredients."$(ing)" run return run tellraw @s {"text": "Unknown ingredient: $(ing). See alembic:admin/ingredients", "color": "red"}
$execute if data storage alembic:recipes entries[{potion:"$(potion)",ing:"$(ing)"}] run return run tellraw @s {"text": "$(ing) already makes $(potion)", "color": "red"}
$data modify storage alembic:tmp set set value {potion:"$(potion)",n:$(n),ing:"$(ing)"}
$data modify storage alembic:tmp set.old set from storage alembic:recipes entries[{potion:"$(potion)",n:$(n)}].ing
$data modify storage alembic:tmp set.other set from storage alembic:recipes map."$(ing)"
function alembic:admin/internal/free with storage alembic:tmp set
execute if data storage alembic:tmp set.other run function alembic:admin/internal/swap with storage alembic:tmp set
function alembic:admin/internal/assign with storage alembic:tmp set
function alembic:shuffle/hints
$tellraw @s ["",{"text": "$(potion) recipe $(n) now uses $(ing)", "color": "green"}]

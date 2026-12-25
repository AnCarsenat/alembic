# {mod, ing}. mod is long, strong, splash or lingering. Swaps if ing is already in use.
$execute unless data storage alembic:recipes modifier_entries[{mod:"$(mod)"}] run return run tellraw @s {"text": "Unknown modifier: $(mod). Use long, strong, splash or lingering", "color": "red"}
$execute unless data storage alembic:data modifiers."$(ing)" run return run tellraw @s {"text": "$(ing) is not a modifier candidate. See alembic:admin/ingredients", "color": "red"}
$execute if data storage alembic:recipes modifier_entries[{mod:"$(mod)",ing:"$(ing)"}] run return run tellraw @s {"text": "$(ing) is already the $(mod) modifier", "color": "red"}
$data modify storage alembic:tmp set set value {mod:"$(mod)",ing:"$(ing)"}
$data modify storage alembic:tmp set.old set from storage alembic:recipes modifier_entries[{mod:"$(mod)"}].ing
$data modify storage alembic:tmp set.other set from storage alembic:recipes modifiers."$(ing)"
function alembic:admin/internal/modifier_free with storage alembic:tmp set
execute if data storage alembic:tmp set.other run function alembic:admin/internal/modifier_swap with storage alembic:tmp set
function alembic:admin/internal/modifier_assign with storage alembic:tmp set
function alembic:shuffle/hints
$tellraw @s ["",{"text": "The $(mod) modifier is now $(ing)", "color": "green"}]

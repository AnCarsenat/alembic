# {ing}
$execute unless data storage alembic:data bases."$(ing)" run return run tellraw @s {"text": "$(ing) is not an awkward potion candidate. See alembic:admin/ingredients", "color": "red"}
$data modify storage alembic:recipes base set from storage alembic:data bases."$(ing)"
function alembic:shuffle/hints
$tellraw @s ["",{"text": "Awkward potions are now made with $(ing)", "color": "green"}]

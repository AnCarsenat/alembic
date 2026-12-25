# {potion}
$execute unless data storage alembic:recipes entries[{potion:"$(potion)"}] run return run tellraw @s {"text": "Unknown potion: $(potion). See alembic:admin/recipes", "color": "red"}
$tellraw @s ["",{"text": "$(potion):", "color": "gray"},{"text": " 1. "},{"storage": "alembic:recipes", "nbt": "entries[{potion:\"$(potion)\",n:1}].ing", "color": "green"},{"text": " 2. "},{"storage": "alembic:recipes", "nbt": "entries[{potion:\"$(potion)\",n:2}].ing", "color": "green"}]

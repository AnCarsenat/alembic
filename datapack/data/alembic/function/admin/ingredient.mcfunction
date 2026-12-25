# {ing}
$execute if data storage alembic:recipes base{ing:"$(ing)"} run return run tellraw @s ["",{"text": "$(ing): ", "color": "gray"},{"text": "makes awkward potions", "color": "green"}]
$execute if data storage alembic:data bases."$(ing)" run return run tellraw @s ["",{"text": "$(ing): ", "color": "gray"},{"text": "unused, brews sludge", "color": "dark_gray"}]
$execute if data storage alembic:recipes modifiers."$(ing)" run return run tellraw @s ["",{"text": "$(ing): modifier, ", "color": "gray"},{"storage": "alembic:recipes", "nbt": "modifiers.\"$(ing)\"", "color": "green"}]
$execute if data storage alembic:data modifiers."$(ing)" run return run tellraw @s ["",{"text": "$(ing): ", "color": "gray"},{"text": "unused, brews sludge", "color": "dark_gray"}]
$execute unless data storage alembic:data ingredients."$(ing)" run return run tellraw @s {"text": "Unknown ingredient: $(ing). See alembic:admin/ingredients", "color": "red"}
$execute unless data storage alembic:recipes map."$(ing)" run return run tellraw @s ["",{"text": "$(ing): ", "color": "gray"},{"text": "unused, brews sludge", "color": "dark_gray"}]
$tellraw @s ["",{"text": "$(ing): ", "color": "gray"},{"storage": "alembic:recipes", "nbt": "map.\"$(ing)\"", "color": "green"}]

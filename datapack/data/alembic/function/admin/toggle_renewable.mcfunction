execute if data storage alembic:settings {block_renewable:1} run return run function alembic:admin/internal/renewable_on
data modify storage alembic:settings block_renewable set value 1
tellraw @s ["",{"text": "Renewable vanilla potions: removed", "color": "yellow"}]

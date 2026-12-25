# {potion}
$execute unless data storage alembic:data give."$(potion)" run return run tellraw @s {"text": "Unknown potion: $(potion). See alembic:admin/give_menu", "color": "red"}
$function alembic:admin/internal/give/$(potion)

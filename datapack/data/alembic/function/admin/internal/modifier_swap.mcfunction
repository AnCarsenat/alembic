$function alembic:admin/internal/modifier_assign {mod:"$(other)",ing:"$(old)"}
$tellraw @s ["",{"text": "The $(other) modifier is now $(old)", "color": "yellow"}]

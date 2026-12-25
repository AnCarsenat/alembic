$data modify storage alembic:recipes entries[{ing:"$(ing)"}] merge from storage alembic:data ingredients.$(old)
$data modify storage alembic:recipes map.$(old) set value "$(other)"
$tellraw @s ["",{"text": "$(other) now uses $(old) instead of $(ing)", "color": "yellow"}]

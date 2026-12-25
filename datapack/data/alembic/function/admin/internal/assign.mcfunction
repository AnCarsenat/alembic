$data modify storage alembic:recipes entries[{potion:"$(potion)",n:$(n)}] merge from storage alembic:data ingredients.$(ing)
$data modify storage alembic:recipes map.$(ing) set value "$(potion)"

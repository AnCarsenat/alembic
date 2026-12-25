$execute unless data storage alembic:recipes map.$(ing) run return run function alembic:potion/sludge {slot:"$(slot)"}
$data modify storage alembic:tmp brew.potion set from storage alembic:recipes map.$(ing)
function alembic:identify/give with storage alembic:tmp brew

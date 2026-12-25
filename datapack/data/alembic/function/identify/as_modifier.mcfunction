$execute unless data storage alembic:recipes modifiers.$(ing) run return run function alembic:potion/sludge {slot:"$(slot)"}
$data modify storage alembic:tmp brew.mod set from storage alembic:recipes modifiers.$(ing)
function alembic:identify/modify with storage alembic:tmp brew
function alembic:identify/give_vanilla with storage alembic:tmp brew

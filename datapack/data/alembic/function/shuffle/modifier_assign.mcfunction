$data modify storage alembic:tmp entry set from storage alembic:tmp modifiers[$(i)]
$data remove storage alembic:tmp modifiers[$(i)]
$data modify storage alembic:tmp entry merge value {mod:"$(mod)",name:"$(name)"}
data modify storage alembic:recipes modifier_entries append from storage alembic:tmp entry
function alembic:shuffle/modifier_map with storage alembic:tmp entry

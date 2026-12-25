$data modify storage alembic:tmp entry set from storage alembic:tmp $(tier)[$(i)]
$data remove storage alembic:tmp $(tier)[$(i)]
$data modify storage alembic:tmp entry merge value {potion:"$(potion)",name:"$(name)",n:$(n)}
data modify storage alembic:recipes entries append from storage alembic:tmp entry
function alembic:shuffle/map with storage alembic:tmp entry

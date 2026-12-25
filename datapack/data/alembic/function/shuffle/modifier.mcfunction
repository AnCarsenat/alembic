$data modify storage alembic:tmp extra set value {mod:"$(mod)",name:"$(name)"}
$execute store result storage alembic:tmp extra.i int 1 run random value 0..$(max) alembic:extras
function alembic:shuffle/modifier_assign with storage alembic:tmp extra

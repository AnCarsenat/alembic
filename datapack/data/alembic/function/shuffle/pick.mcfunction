$data modify storage alembic:tmp pick set value {tier:"$(tier)",potion:"$(potion)",name:"$(name)",n:$(n)}
$execute store result storage alembic:tmp pick.i int 1 run random value 0..$(max) alembic:shuffle
function alembic:shuffle/assign with storage alembic:tmp pick

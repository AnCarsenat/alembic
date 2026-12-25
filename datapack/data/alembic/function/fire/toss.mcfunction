$execute store result storage alembic:tmp toss.x double 0.001 run random value $(x)
execute store result storage alembic:tmp toss.y double 0.001 run random value 260..460
$execute store result storage alembic:tmp toss.z double 0.001 run random value $(z)
function alembic:fire/summon with storage alembic:tmp toss

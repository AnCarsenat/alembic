$data modify storage alembic:tmp note set value {slot:"$(slot)",pre:"Awkward potion"}
$data modify storage alembic:tmp note.kind set from entity @s $(path).components."minecraft:custom_data".alembic.kind
execute store result storage alembic:tmp note.i int 1 run random value 0..59
function alembic:identify/note_entry with storage alembic:tmp note
function alembic:identify/note_write with storage alembic:tmp note

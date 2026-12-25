$execute unless data storage alembic:recipes base{ing:"$(ing)"} run return run function alembic:potion/sludge {slot:"$(slot)"}
$item replace entity @s $(slot) with minecraft:potion[potion_contents={potion:"minecraft:awkward"}]

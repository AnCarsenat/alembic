# A modifier that does not apply to this potion hands it back unchanged.
$execute unless data storage alembic:data effects.$(mod).$(item)_$(potion) run title @s actionbar {text:"That ingredient has no effect on this potion",color:"gray"}
$data modify storage alembic:tmp brew merge from storage alembic:data effects.$(mod).$(item)_$(potion)

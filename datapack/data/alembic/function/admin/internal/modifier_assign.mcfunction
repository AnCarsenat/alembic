$data modify storage alembic:recipes modifier_entries[{mod:"$(mod)"}] merge from storage alembic:data modifiers.$(ing)
$data modify storage alembic:recipes modifiers.$(ing) set value "$(mod)"

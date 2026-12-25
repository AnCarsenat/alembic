# Players cannot have their data changed; the damage and landing fire cover them.
execute unless entity @s[type=minecraft:player] run data modify entity @s Fire set value 100s
damage @s 8 minecraft:in_fire

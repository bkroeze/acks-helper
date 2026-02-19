import parsers


result =  parsers.parse_additive_table([
        [1, [
            "Alertness", "Ambushing", "Animal Reflexes",
            "Endurance", "Evasion", 
            "Path Finding", "Natural Stealth"
            ]
        ],
        [5, "Experience & Hardiness"],
    [9, "Border Fort"]
])

for row in result:
    print(row)


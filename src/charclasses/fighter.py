from ..models import BaseCharacterClass, CharacterStats
from ..parsers import parse_additive_table, parse_sparse_table

FIGHTER_ATTACKS = parse_sparse_table(
    [
        ["1", 10],
        ["2-3", 9],
        ["4", 8],
        ["5-6", 7],
        ["7", 6],
        ["8-9", 5],
        ["10", 4],
        ["11-12", 3],
        ["13", 2],
        ["14", 1],
    ]
)

FIGHTER_DAMAGE_BONUS = parse_sparse_table(
    ["1-2", 1],
    ["3-5", 2],
    ["6-8", 3],
    ["9-11", 4],
    ["12-14", 5]
)

FIGHTER_XP = [
    0,
    2000,
    4000,
    8000,
    16000,
    32000,
    65000,
    130000,
    250000,
    370000,
    490000,
    610000,
    730000,
    850000
]

FIGHTER_TITLES = [
    "Man-at-Arms",
    "Warrior",
    "Swordsman",
    "Hero",
    "Exemplar",
    "Myrmidon",
    "Champion",
    "Epic Hero",
    "Warlord",
    "Warlord 10",
    "Warlord 11",
    "Warlord 12",
    "Warlord 13",
    "Overlord"
]

FIGHTER_POWERS = parse_additive_table([
    [1, "Manual of Arms"],
    [5, "Battlefield Prowess"],
    [9, "Castle"]
])

FIGHTER_PROFICIENCIES = parse_additive_table([
    [1, ["class", "general"]],
    [3, "class"],
    [5, "general"]
    [6, "class"],
    [9, ["class", "general"]],
    [12, "class"],
    [13, "general"]
])

FIGHTER_SAVES = {
    "PARALYSIS": parse_sparse_table(
        [
            ["1", 13],
            ["2-3", 12],
            ["4", 11],
            ["5-6", 10],
            ["7", 9],
            ["8-9", 8],
            ["10", 7],
            ["11-12", 6],
            ["13", 5],
            ["14", 4],
        ]
    ),
    "DEATH": parse_sparse_table(
        [
            ["1", 14],
            ["2-3", 13],
            ["4", 12],
            ["5-6", 11],
            ["7", 10],
            ["8-9", 9],
            ["10", 8],
            ["11-12", 7],
            ["13", 6],
            ["14", 5],
        ]
    ),
    "BLAST": parse_sparse_table(
        [
            ["1", 15],
            ["2-3", 14],
            ["4", 13],
            ["5-6", 12],
            ["7", 11],
            ["8-9", 10],
            ["10", 9],
            ["11-12", 8],
            ["13", 7],
            ["14", 6],
        ]
    ),
    "IMPLEMENTS": parse_sparse_table(
        [
            ["1", 16],
            ["2-3", 15],
            ["4", 14],
            ["5-6", 13],
            ["7", 12],
            ["8-9", 11],
            ["10", 10],
            ["11-12", 9],
            ["13", 8],
            ["14", 7],
        ]
    ),
    "SPELLS": parse_sparse_table(
        [
            ["1", 17],
            ["2-3", 16],
            ["4", 15],
            ["5-6", 14],
            ["7", 13],
            ["8-9", 12],
            ["10", 11],
            ["11-12", 10],
            ["13", 9],
            ["14", 8],
        ]
    ),
}

FIGHTER_TEMPLATES = parse_sparse_table(
    [
        [
            "3-4",
            {
                "TEMPLATE": "Thug",
                "PROFICIENCIES": ["Combat Ferocity", "Intimidation"],
                "EQUIPMENT": [
                    "Short bow",
                    "quiver with 20 arrows",
                    "morning star",
                    "scarred leather armor",
                    "wool tunic and pants",
                    "embossed belt",
                    "low boots",
                    "backpack",
                    "waterskin1 week's iron rations",
                    "(enc. 4 4/6 st)",
                ],
            },
        ],
        [
            "5-6",
            {
                "TEMPLATE": "Ravager",
                "PROFICIENCIES": ["Beserkergang", "Endurance"],
                "EQUIPMENT": [
                    "Long bearded axe",
                    "francisca",
                    "chain mail armor",
                    "thick wool cloak",
                    "wool tunic and pants",
                    "leather belt",
                    "low boots",
                    "belt pouch",
                    "small sack",
                    "waterskin",
                    "1 week's iron rations",
                    "(enc. 6 4/6 st)",
                ],
            },
        ],
        [
            "7-8",
            {
                "TEMPLATE": "Corsair",
                "PROFICIENCIES": ["Swashbuckling", "Seafaring"],
                "EQUIPMENT": [
                    "Short bow",
                    "quiver with 20 arrows",
                    "scimitar",
                    "2 well-balanced daggers with boot-sheathes",
                    "leather armor",
                    "colorful tunic and pants",
                    "silk girdle",
                    "leather duelist's gloves",
                    "high boots",
                    "small sack",
                    "50' rope",
                    "grappling hook",
                    "waterskin",
                    "1 week's iron rations",
                    "4gp",
                    "(enc. 5 3/6 st)",
                ],
            },
        ],
        [
            "9-10",
            {
                "TEMPLATE": "Auxialiary",
                "PROFICIENCIES": ["Skirmishing", "Labor (construction)"],
                "EQUIPMENT": [
                    "3 javelins",
                    "short sword",
                    "wooden shield",
                    "chain mail armor",
                    "armiger's tunic and pants",
                    "embossed belt",
                    "high boots",
                    "backpack",
                    "laborer's tools",
                    "mess kit",
                    "flask of military oil",
                    "tinderbox",
                    "1 week's iron rations",
                    "10gp",
                    "(enc. 8 3/6 st)",
                ],
            },
        ],
        [
            "11-12",
            {
                "TEMPLATE": "Legionary",
                "PROFICIENCIES": [
                    "Fighting Style Specialization (Weapon and Shield)",
                    "Siege Engineering",
                ],
                "EQUIPMENT": [
                    "Military-issue spear and short sword",
                    "steel shield re-painted many times",
                    "slightly battered banded plate armor",
                    "armiger's tunic and pants",
                    "embossed belt",
                    "high boots",
                    "backpack",
                    "laborer's tools",
                    "mess kit",
                    "flask of military oil",
                    "tinderbox",
                    "waterskin",
                    "1 week's iron rations",
                    "20gp",
                    "(enc. 10 st)",
                ],
            },
        ],
        [
            "13-14",
            {
                "TEMPLATE": "Gladiator",
                "PROFICIENCIES": ["Weapon Focus (Swords and Daggers)", "Seduction"],
                "EQUIPMENT": [
                    "2 swords",
                    "heavy arena armor",
                    "plumed heavy helmet with visor and crest",
                    "armiger's tunic and pants",
                    "sandals",
                    "small sack",
                    "amphora of oil (for polishing body)",
                    "1 week's iron rations",
                    "38gp in arena winnings",
                    "(enc. 6 st)",
                ],
            },
        ],
        [
            "15-16",
            {
                "TEMPLATE": "Signifier",
                "PROFICIENCIES": ["Command", "Manual of Arms 2"],
                "EQUIPMENT": [
                    "Military-issue spear and sword",
                    "steel shield bearing Imperial eagle",
                    "banded plate armor",
                    "banner flag bearing winged sun",
                    "armiger's tunic and pants",
                    "low boots",
                    "short gloves",
                    "backpack",
                    "mess kit",
                    "tinderbox",
                    "waterskin",
                    "1 week's iron rations",
                    "57gp in back pay",
                    "(enc. 9 5/6 st, or 8 5/6 st without banner)",
                ],
            },
        ],
        [
            "17-18",
            {
                "TEMPLATE": "Cataphract",
                "PROFICIENCIES": ["Mounted Combat", "Military Strategy"],
                "EQUIPMENT": [
                    "composite bow",
                    "quiver with 20 arrows",
                    "polished sword",
                    "steel shield bearing noble house's crest",
                    "lamellar armor",
                    "armiger's tunic and pants",
                    "high boots",
                    "medium riding horse",
                    "riding saddle and tack",
                    "saddlebag",
                    "waterskin",
                    "1 week's iron rations",
                    "2gp",
                    "(enc. 7 2/6 st with rations on horse)",
                ],
            },
        ],
    ]
)


class Fighter(BaseCharacterClass):
    def __init__(self, stats: CharacterStats | None, template_roll=0, level=1):
        super().__init__(
            stats = stats,
            template_roll = template_roll,
            level = level,
            key_attribute = "STR",
            secondary_attributes = ["CON", "DEX", "WIL"],
            hit_dice = "1d8",
            max_level = 14,
            class_attacks = FIGHTER_ATTACKS,
            class_powers = FIGHTER_POWERS,
            class_proficiencies = FIGHTER_PROFICIENCIES,
            class_reqs = None,
            class_saves = FIGHTER_SAVES,
            class_templates = FIGHTER_TEMPLATES,
            class_titles = FIGHTER_TITLES,
            class_xp=FIGHTER_XP
        )

    def get_cleaves(self, level: int):
        return level

    def get_combat_proficiencies(self):
        return [
            "All Armor",
            "All Weapons",
            "Dual Weapon",
            "Two-Handed weapon",
            "Sword and Shield",
        ]

    def get_proficiencies(self):
        level = self.level
        choices = ["Fighter", "General"]
        choices.extend(self.get_template()["PROFICIENCIES"])
        if level >= 3:
            choices += "Fighter"
        if level >= 5:
            choices += "General"
        if level >= 6:
            choices += "Fighter"
        if level >= 9:
            choices.extend(["Fighter", "General"])
        if level >= 12:
            choices += "Fighter"
        if level >= 13:
            choices += "General"

        choices.sort()
        return choices


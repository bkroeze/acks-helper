from ..acks_character import AcksCharacter, CharacterStats
from ..parsers import (
    parse_sparse_table,
    parse_additive_table,
)
from src.charclasses.fighter import FIGHTER_XP, FIGHTER_PROFICIENCIES

EXPLORER_ATTACKS = parse_sparse_table(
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

EXPLORER_SAVES = {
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

EXPLORER_TEMPLATES = parse_sparse_table(
    [
        [
            "3-4",
            {
                "TEMPLATE": "Wanderer",
                "PROFICIENCIES": ["Running", "Labor (construction)"],
                "EQUIPMENT": [
                    "Short bow",
                    "quiver with 20 arrows",
                    "old spear",
                    "hand axe",
                    "battered leather armor",
                    "deep cowled traveler's cloak",
                    "wool tunic and pants",
                    "leather belt",
                    "well-worn high boots",
                    "backpack",
                    "tinderbox",
                    "6 torches",
                    "waterskin",
                    "2 weeks' iron rations",
                    "(enc. 7 st)",
                ],
            },
        ],
        [
            "5-6",
            {
                "TEMPLATE": "Cartographer",
                "PROFICIENCIES": ["Land Surveying", "Mapping"],
                "EQUIPMENT": [
                    "Short bow",
                    "quiver with 20 arrows",
                    "spear",
                    "hand axe",
                    "leather armor",
                    "hooded cloak",
                    "wool tunic and pants",
                    "embossed belt",
                    "sturdy low boots",
                    "backpack",
                    "tattered cartographic journal",
                    "quill and ink",
                    "tinderbox",
                    "12 torches",
                    "2 weeks' iron rations",
                    "6gp",
                    "(enc. 8 2/6 st)",
                ],
            },
        ],
        [
            "7-8",
            {
                "TEMPLATE": "Mariner",
                "PROFICIENCIES": ["Swashbuckling", "Seafaring"],
                "EQUIPMENT": [
                    "Short bow",
                    "quiver with 20 arrows",
                    "scimitar",
                    "dagger",
                    "leather armor",
                    "mariner's tunic and pants",
                    "fancy red sash",
                    "polished high boots",
                    "backpack",
                    "50' rope",
                    "grappling hook",
                    "tinderbox",
                    "12 torches",
                    "wineskin",
                    "2 weeks' iron rations",
                    "4gp",
                    "(enc. 8 2/6 st)",
                ],
            },
        ],
        [
            "9-10",
            {
                "TEMPLATE": "Pathfinder",
                "PROFICIENCIES": ["Precise Shooting", "Tracking"],
                "EQUIPMENT": [
                    "Sturdy long bow",
                    "quiver with 20 arrows",
                    "spear",
                    "short sword",
                    "dagger",
                    "scale armor",
                    "wind-battered fur cloak",
                    "wool tunic and pants",
                    "leather belt",
                    "low boots",
                    "backpack",
                    "lantern",
                    "tinderbox",
                    "1 flask of common oil",
                    "blanket",
                    "50' rope",
                    "12 iron spikes",
                    "small hammer",
                    "waterskin",
                    "1 week's iron rations",
                    "(enc. 9 5/6 st)",
                ],
            },
        ],
        [
            "11-12",
            {
                "TEMPLATE": "Mountaineer",
                "PROFICIENCIES": ["Climbing", "Mountaineering"],
                "EQUIPMENT": [
                    "crossbow",
                    "case with 30 bolts",
                    "net",
                    "short sword",
                    "dagger",
                    "chainmail armor",
                    "hooded cloak",
                    "dark tunic and pants",
                    "low hiking boots",
                    "backpack",
                    "small sack",
                    "4 stakes and mallet",
                    "6 iron spikes",
                    "50' rope",
                    "2 flasks of military oil",
                    "tinderbox",
                    "6 torches",
                    "waterskin",
                    "1 week's iron rations",
                    "12gp",
                    "(enc. 10 st)",
                ],
            },
        ],
        [
            "13-14",
            {
                "TEMPLATE": "Scout",
                "PROFICIENCIES": ["Passing without Trace", "Survival"],
                "EQUIPMENT": [
                    "composite bow",
                    "quiver with 20 arrows",
                    "2 short swords",
                    "chain mail armor",
                    "grey-green traveler's cloak",
                    "wool tunic and pants",
                    "leather belt",
                    "high boots",
                    "backpack",
                    "50' rope",
                    "grappling hook",
                    "tinderbox",
                    "6 torches",
                    "1 week's iron rations",
                    "11gp",
                    "(enc. 9 1/6 st)",
                ],
            },
        ],
        [
            "15-16",
            {
                "TEMPLATE": "Monster Hunter",
                "PROFICIENCIES": ["Skirmishing", "Trapping"],
                "EQUIPMENT": [
                    "Shortbow",
                    "quiver with 20 arrows",
                    "spear",
                    "short sword",
                    "net",
                    "chain mail armor",
                    "hunter green cloak, tunic, and pants",
                    "leather belt",
                    "low boots",
                    "backpack",
                    "2 lbs garlic",
                    "2 lbs wolfsbane",
                    "2 vials of holy water",
                    "50' rope",
                    "6 torches",
                    "tinderbox",
                    "waterskin",
                    "1 week's iron rations",
                    "19gp",
                    "(enc. 10 st)",
                ],
            },
        ],
        [
            "17-18",
            {
                "TEMPLATE": "Outrider",
                "PROFICIENCIES": ["Mounted Combat", "Riding"],
                "EQUIPMENT": [
                    "composite bow",
                    "quiver with 20 arrows",
                    "scimitar",
                    "scale armor",
                    "traveler's tunic and pants",
                    "riding boots",
                    "light riding horse",
                    "riding saddle and tack",
                    "leather saddlebag",
                    "waterskin",
                    "1 week's iron rations",
                    "(enc. 4 1/3 st with rations on horse)",
                ],
            },
        ],
        [
            "17-18",
            {
                "TEMPLATE": "",
                "PROFICIENCIES": [""],
                "EQUIPMENT": [],
            },
        ],
    ]
)

EXPLORER_TITLES = [
    "Scout",
    "outrider",
    "Forester",
    "Explorer",
    "Guide",
    "tracker",
    "Wayfinder",
    "ranger",
    "Warden",
    "Warden 10",
    "Warden 11",
    "Warden 12",
    "Warden 13",
    "Lord",
]

EXPLORER_XP = FIGHTER_XP

EXPLORER_POWERS = parse_additive_table(
    [
        [
            1,
            [
                "Alertness",
                "Ambushing",
                "Animal Reflexes",
                "Endurance",
                "Evasion",
                "Path Finding",
                "Natural Stealth",
            ],
        ],
        [5, "Experience & Hardiness"],
        [9, "Border Fort"],
    ]
)

EXPLORER_PROFICIENCIES = parse_additive_table(
    [
        [1, [
            "Armor (very light, light, medium)",
            "All Missile Weapons",
            "Melee Weapons (tiny, small, medium)Dual Weapon",
            "Two-Handed weapon",
            "Sword and Shield",
            "class", 
            "general"]
        ],
        [3, "class"],
        [6, "class"],
        [9, ["class", "general"]],
        [12, "class"],
        [13, "general"],
    ]
)

class Explorer(AcksCharacter):
    def __init__(self, stats: CharacterStats | None, template_roll=0, level=1):
        super().__init__(
            stats=stats,
            template_roll=template_roll,
            level=level,
            key_attribute="CON",
            secondary_attributes=["STR", "DEX", "WIL"],
            hit_dice="d6",
            max_level=14,
            class_attacks=EXPLORER_ATTACKS,
            class_powers=EXPLORER_POWERS,
            class_proficiencies=EXPLORER_PROFICIENCIES,
            class_reqs=None,
            class_saves=EXPLORER_SAVES,
            class_templates=EXPLORER_TEMPLATES,
            class_titles=EXPLORER_TITLES,
            class_xp=EXPLORER_XP,
        )

    def get_cleaves(self, level: int):
        return level

from dataclasses import dataclass
from parsers import parse_sparse_table
import dice

# A Character's statistics


@dataclass
class CharacterStats:
    STR: int
    INT: int
    WIL: int
    DEX: int
    CON: int
    CHA: int


ATTRIBUTE_MODIFIERS = parse_sparse_table(
    [
        ["3", -3],
        ["4-5", -2],
        ["6-8", -1],
        ["9-12", 0],
        ["13-15", 1],
        ["16-17", 2],
        ["18", 3],
    ]
)

# Experience multiplier, using the "key attribute" of each class when gaining XP
EXPERIENCE_MULTIPLIER = parse_sparse_table(
    [["9-12", 1], ["13-15", 1.05], ["16-18", 1.1]]
)


def roll_stats(key: str, secondary: list[str], requirements):
    rolls = [
        int(dice.roll(x)) for x in ("5d6^3", "4d6^3", "4d6^3", "3d6", "3d6", "3d6")
    ]
    ordering = [key]
    possibles = secondary[:]
    while len(possibles) > 2:
        drop = int(dice.roll(f"1d{len(possibles)}")) - 1
        del possibles[drop]
    ordering.extend(possibles)
    ordering.extend(
        x for x in ("STR", "CON", "INT", "DEX", "WIL", "CHA") if x not in ordering
    )
    statmap = {}
    ix = 0
    for stat in ordering:
        statmap[stat] = rolls[ix]
        ix += 1
    return CharacterStats(**statmap)


class AcksCharacter:
    def __init__(
        self,
        stats: CharacterStats | None = None,
        template_roll: int = 3,
        level=1,
        key_attribute="",
        secondary_attributes: list[str] = [],
        hit_dice: str = "1d6",
        max_level=14,
        class_attacks: dict[int, list[int]] = {},
        class_powers: dict[int, list[str]] = {},
        class_proficiencies: dict[int, list[str]] = {},
        class_reqs: CharacterStats | None = None,
        class_saves: dict[str, dict[int, int]] = {},
        class_templates: dict = {},
        class_titles: list[str] = [],
        class_xp: list[int] = [],
    ):
        self.class_attacks = class_attacks
        self.class_powers = class_powers
        self.class_proficiencies = class_proficiencies
        self.class_saves = class_saves
        self.class_titles = class_titles
        self.class_xp = class_xp

        self.hit_dice = hit_dice
        self.max_level = max_level
        self.hp = 0 # will be set during levelling

        template_roll = self._ensure_template_roll(template_roll)
        template = class_templates[str(template_roll)]
        if not template:
            print(class_templates)
            raise(f"No such template: {template_roll}")
        print(template)
        self.template = template
        self.stats = self._ensure_stats(
            stats, key_attribute, secondary_attributes, class_reqs
        )

        self.set_level(level)
        self.equipment = template["EQUIPMENT"]

    def _ensure_stats(
        self,
        stats: CharacterStats | None,
        key_attribute: str,
        secondary_attributes: list[str],
        class_reqs: CharacterStats | None,
    ):
        work_stats = stats
        if not work_stats:
            work_stats = roll_stats(key_attribute, secondary_attributes, class_reqs)
        return work_stats

    def _ensure_template_roll(self, roll: int):
        work_roll = roll
        if work_roll == 0:
            work_roll = int(dice.roll("3d6"))
        elif work_roll < 3:
            work_roll = 3
        elif work_roll > 18:
            work_roll = 18
        return work_roll

    def _get_proficiencies(self):
        profs = self.class_proficiencies[str(self.level)][:]
        profs.extend(self.template["PROFICIENCIES"])
        profs.sort()
        return profs
    
    def _reroll_hp(self):
        """When levelling, reroll HP, ensuring at least one greater than last level."""
        curr = self.hp or 0
        con_mod = ATTRIBUTE_MODIFIERS[str(self.stats.CON)]
        hp = int(dice.roll(f"{self.level}{self.hit_dice}")) + self.level * con_mod
        if hp <= curr:
            hp = curr + 1
        self.hp = hp

    def get_cleaves(self):
        return 1

    def get_save(self, name: str):
        key = name.upper()
        if key not in self.class_saves:
            raise (f"No such save: {key}")
        table = self.class_saves[key]
        level = self.level
        if level not in table:
            raise (f"Couldn't find level {level} in {key}")
        return table[level]

    def add_xp(self, xp: int):
        current = self.level
        self.xp += xp
        if current < self.max_level:
            target = self.class_xp[current + 1]
            if self.xp >= target:
                self.set_level(self.level + 1, self.xp)
                print(f"{self.name} now level {self.level}")

    def set_level(self, level: int, xp=0):
        if level > self.max_level:
            print("Already at max level")
            return
        self.attack_throw = self.class_attacks[str(level)]
        self.level = level
        self.powers = self.class_powers[str(level)]
        self.proficiencies = self._get_proficiencies()
        self.title = self.class_titles[level-1]
        self.xp = xp if xp else self.class_xp[level-1]
        self._reroll_hp()

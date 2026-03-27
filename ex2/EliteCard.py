from ex2.Magical import Magical
from ex2.Combatable import Combatable
from ex0.Card import Card  # done


class EliteCard(Card, Combatable, Magical):
    def __init__(
        self,
        name: str,
        cost: int,
        rarity: str,
        attack_damage: int,
        combat_type: str,
        health: int,
        mana_reserve: int,
    ) -> None:
        super().__init__(name, cost, rarity)
        self.attack_damage = attack_damage
        self.combat_type = combat_type
        self.health = health
        self.mana_reserve = mana_reserve
        self.shield = 1

    # abstract method Card

    def play(self, game_state: dict) -> dict:
        return {
            "card_played": self.name,
            "mana_used": self.cost,
            "effect": "Elite card deployed to battlefield",
        }

    # abstract methods Combatable

    def attack(self, target) -> dict:
        return {
            "attacker": self.name,
            "target": target,
            "damage": self.attack_damage,
            "combat_type": self.combat_type,
        }

    def defend(self, incoming_damage: int) -> dict:
        if incoming_damage >= self.health:
            damage_blocked = self.health
            self.health = 0
            return {
                "defender": self.name,
                "damage_taken": incoming_damage,
                "damage_blocked": damage_blocked,
                "still_alive": False,
            }
        damage_blocked = incoming_damage + self.shield
        self.health = self.health - (incoming_damage - self.shield)
        return {
            "defender": self.name,
            "damage_taken": incoming_damage,
            "damage_blocked": damage_blocked,
            "still_alive": True,
        }

    def get_combat_stats(self) -> dict:
        return {
            "attack_damage": self.attack_damage,
            "combat_type": self.combat_type,
            "health": self.health,
        }

    # abstract methods Magical

    def cast_spell(self, spell_name: str, targets: list) -> dict:
        mana_used = len(targets) * 2
        if mana_used > self.mana_reserve:
            return {
                "caster": self.name,
                "spell": spell_name,
                "targets": targets,
                "error": "Not enough mana to use spell",
            }
        self.mana_reserve -= mana_used
        return {
            "caster": self.name,
            "spell": spell_name,
            "targets": targets,
            "mana_used": mana_used,
        }

    def channel_mana(self, amount: int) -> dict:
        self.mana_reserve += amount
        return {
            "channeled": amount,
            "total_mana": self.mana_reserve,
        }

    def get_magic_stats(self) -> dict:
        return {
            "mana_reserve": self.mana_reserve,
        }

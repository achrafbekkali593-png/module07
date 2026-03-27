from ex0.Card import Card


class SpellCard(Card):
    def __init__(
        self, name: str, cost: int, rarity: str, effect_type: str
    ) -> None:
        super().__init__(name, cost, rarity)
        self.effect_type = effect_type

    def play(self, game_state: dict) -> dict:  # TODO
        effect_dict = {
            "damage": f"Deal {str(self.cost)} damage to target",
            "heal": "Restore health to target",
            "buff": "Increase target stats",
            "debuff": "Reduce target stats",
        }
        if self.effect_type in effect_dict:
            if self.effect_type == "damage":
                result = effect_dict[self.effect_type]
            elif self.effect_type == "heal":
                result = effect_dict[self.effect_type]
            elif self.effect_type == "buff":
                result = effect_dict[self.effect_type]
            elif self.effect_type == "debuff":
                result = effect_dict[self.effect_type]
        else:
            result = "Unknown spell effect"
        return {
            "card_played": self.name,
            "mana_used": self.cost,
            "effect": result,
        }

    def resolve_effect(self, targets: list) -> dict:
        results = []
        for target in targets:
            results.append(
                {
                    "target": target,
                    "effect_type": self.effect_type,
                    "spell_cost": self.cost,
                }
            )
        return {
            "spell": self.name,
            "targets": results,
            "consumed": True,
        }

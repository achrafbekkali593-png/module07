from ex0.Card import Card
from ex0.CreatureCard import CreatureCard
from ex1.SpellCard import SpellCard
from ex1.ArtifactCard import ArtifactCard
import random


class Deck:
    def __init__(self) -> None:
        self.cards_list = []

    def add_card(self, card: Card) -> None:
        self.cards_list.append(card)

    def remove_card(self, card_name: str) -> bool:
        original_len = len(self.cards_list)
        self.cards_list = [c for c in self.cards_list if c.name != card_name]
        return len(self.cards_list) < original_len

    def shuffle(self) -> None:
        random.shuffle(self.cards_list)

    def draw_card(self) -> Card:
        if not self.cards_list:
            raise IndexError("empty deck")
        card_draw = self.cards_list.pop(0)
        return card_draw

    def get_deck_stats(self) -> dict:

        total_cards = len(self.cards_list)
        if total_cards == 0:
            return {
                "total_cards": 0,
                "creatures": 0,
                "spells": 0,
                "artifacts": 0,
                "avg_cost": 0,
            }
        creatures = 0
        spells = 0
        artifacts = 0
        total_cost = 0

        for card in self.cards_list:
            if isinstance(card, CreatureCard):
                creatures += 1
            elif isinstance(card, SpellCard):
                spells += 1
            elif isinstance(card, ArtifactCard):
                artifacts += 1
            else:
                raise TypeError(f"Unknown card type: {type(card)}")
            total_cost += card.cost

        avg_cost = round(total_cost / total_cards, 1)

        return {
            "total_cards": total_cards,
            "creatures": creatures,
            "spells": spells,
            "artifacts": artifacts,
            "avg_cost": avg_cost,
        }

from ex0.CreatureCard import CreatureCard
from ex1.SpellCard import SpellCard
from ex1.ArtifactCard import ArtifactCard
from ex1.Deck import Deck


def main() -> None:
    deck = Deck()
    print("\n=== DataDeck Deck Builder ===\n")
    print("Building deck with different card types...")
    creature = CreatureCard("Fire Dragon", 5, "Legendary", 7, 5)
    spell = SpellCard("Lightning Bolt", 3, "Rare", "damage")
    artifact = ArtifactCard(
        "Mana Crystal", 2, "Uncommon", 4, "+1 mana per turn"
    )

    for card in [spell, artifact, creature]:
        deck.add_card(card)
    print(f"Deck stats: {deck.get_deck_stats()}\n")
    print("Drawing and playing cards:\n")

    while deck.cards_list:
        card = deck.draw_card()
        print(f"Drew: {card.name} ({type(card).__name__.replace('Card', '')})")
        result = card.play({})
        print(f"Play result: {result}\n")
    print(
        "\nPolymorphism in action: "
        "Same interface, different card behaviors!"
    )


if __name__ == "__main__":
    main()

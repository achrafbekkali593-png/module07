from ex0.CreatureCard import CreatureCard
from ex0.Card import Rarity


def main():
    print("\n=== DataDeck Card Foundation ===\n")
    print("Testing Abstract Base Class Design:\n")

    r = Rarity.LEGENDARY
    fire_dragon = CreatureCard("Fire Dragon", 5, r.value, 7, 5)

    print("CreatureCard Info:")
    print(fire_dragon.get_card_info())
    print("\nPlaying Fire Dragon with 6 mana available:")
    print(f"Playable: {fire_dragon.is_playable(6)}")
    print(f"Play result: {fire_dragon.play({})}\n")
    print("Fire Dragon attacks Goblin Warrior:")
    print(f"Attack result: {fire_dragon.attack_target('Goblin Warrior')}\n")
    print("Testing insufficient mana (3 available):")
    print(f"Playable: {fire_dragon.is_playable(3)}\n")

    print("Abstract pattern successfully demonstrated!")


if __name__ == "__main__":
    main()

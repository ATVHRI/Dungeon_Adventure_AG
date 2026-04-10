import random


def setup_game():
    """Set up the player's starting stats and return them."""
    health = 100
    inventory = []
    return health, inventory


def get_treasures():
    """Return a dictionary of treasures and their values."""
    treasures = {
        "Golden Coin": 10,
        "Ruby Gem": 25,
        "Ancient Scroll": 15,
        "Silver Ring": 20,
        "Dragon Scale": 50,
        "Magic Potion": 30,
        "Old Map": 5,
        "Diamond": 75
    }
    return treasures


def search_room(health, inventory):
    """Search the current room for treasure. Might trigger a trap."""
    treasures = get_treasures()
    treasure_names = list(treasures.keys())

    found_treasure = random.choice(treasure_names)
    trap_hit = random.random() < 0.4

    if trap_hit:
        damage = random.randint(10, 30)
        health = health - damage
        print(f"\nYou triggered a trap! You lost {damage} health.")
    else:
        print("\nNo trap this time, lucky you!")

    inventory.append(found_treasure)
    print(f"You found: {found_treasure} (worth {treasures[found_treasure]} gold)")

    return health, inventory


def show_status(health, inventory):
    """Print the player's current health and inventory."""
    treasures = get_treasures()
    print("\n--- Player Status ---")
    print(f"Health: {health}")
    print(f"Inventory: {inventory if inventory else 'Empty'}")
    total = sum(treasures[item] for item in inventory if item in treasures)
    print(f"Total Treasure Value: {total} gold")
    print("---------------------")


def show_final_summary(health, inventory):
    """Display the final game summary at the end."""
    treasures = get_treasures()
    total = sum(treasures[item] for item in inventory if item in treasures)

    print("\n=============================")
    print("        GAME OVER")
    print("=============================")
    print(f"Final Health: {health}")
    print(f"Treasures Collected: {inventory if inventory else 'None'}")
    print(f"Total Treasure Value: {total} gold")

    if health <= 0:
        print("\nYou ran out of health. Better luck next time!")
    elif len(inventory) > 0:
        print("\nNice haul! You made it out with some loot.")
    else:
        print("\nYou escaped, but empty handed.")
    print("=============================")


def play_game():
    """Main function that runs the dungeon adventure game."""
    print("=============================")
    print("   Welcome to Dungeon Adventure!")
    print("=============================")
    print("You are entering a 5-room dungeon.")
    print("Search for treasure, but watch out for traps!")

    health, inventory = setup_game()
    rooms = 5
    current_room = 1

    while current_room <= rooms and health > 0:
        print(f"\n--- Room {current_room} of {rooms} ---")
        print("What do you want to do?")
        print("1. Search for treasure")
        print("2. Move to the next room")
        print("3. Check health and inventory")
        print("4. Quit game")

        choice = input("\nEnter your choice (1-4): ")

        if choice == "1":
            health, inventory = search_room(health, inventory)
            if health <= 0:
                print("\nYou have died from your injuries!")
                break
            current_room = current_room + 1

        elif choice == "2":
            print(f"\nYou move forward to the next room.")
            current_room = current_room + 1

        elif choice == "3":
            show_status(health, inventory)

        elif choice == "4":
            print("\nYou flee the dungeon!")
            break

        else:
            print("\nThat's not a valid choice. Try 1, 2, 3, or 4.")

    show_final_summary(health, inventory)


play_game()

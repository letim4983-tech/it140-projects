# Leticia Marquez
# Add your full name in the comment above.
# IT 140 Project Two
# Cybersecurity Mission: Stop the Hacker

def show_instructions():
    """Display the game objective and commands."""
    print("Cybersecurity Mission: Stop the Hacker")
    print("Collect all 6 security tools before facing Shadow!")
    print("Move commands: go north, go south, go east, go west")
    print("Collect items: get [item name]")
    print("-----------------------------------")


def show_status(current_room, inventory, rooms):
    """Display the player's current game status."""
    print("\nYou are in the", current_room)
    print("Inventory:", inventory)

    # Display the item available in the current room.
    if "item" in rooms[current_room]:
        print("You see:", rooms[current_room]["item"])

    print("-----------------------------------")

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

# Dictionary containing all rooms, connections, and items.
rooms = {
    "Security Office": {
        "south": "Server Room"
    },
    "IT Department": {
        "south": "Computer Lab",
        "east": "Server Room",
        "item": "Antivirus Software"
    },
    "Server Room": {
        "north": "Security Office",
        "south": "Data Center",
        "east": "Network Room",
        "west": "IT Department",
        "item": "Firewall Key"
    },
    "Network Room": {
        "south": "Security Lab",
        "west": "Server Room",
        "item": "Network Scanner"
    },
    "Computer Lab": {
        "north": "IT Department",
        "item": "Password Decoder"
    },
    "Data Center": {
        "north": "Server Room",
        "south": "Hacker's Hideout",
        "item": "Encryption Key"
    },
    "Security Lab": {
        "north": "Network Room",
        "item": "Security Patch"
    },
    "Hacker's Hideout": {
        "north": "Data Center"
    }
}

def move_player(current_room, direction):
    """Move the player to another room if the direction is valid."""

    if direction in rooms[current_room]:
        return rooms[current_room][direction]
    else:
        print("You cannot go that way!")
        return current_room

def get_item(current_room, inventory):
    """Collect an item from the current room."""

    if "item" in rooms[current_room]:
        item = rooms[current_room]["item"]

        if item not in inventory:
            inventory.append(item)
            print("You collected:", item)
            del rooms[current_room]["item"]
        else:
            print("You already collected this item.")
    else:
        print("There is no item to collect in this room.")

    return inventory

def main():
    """Run the Cybersecurity Mission game."""

    current_room = "Security Office"
    inventory = []

    show_instructions()

    # Continue playing until the player enters the Hacker's Hideout.
    while current_room != "Hacker's Hideout":

        show_status(current_room, inventory, rooms)

        command = input("Enter your move or collect an item: ").lower().strip()

        # Process movement commands.
        if command.startswith("go "):
            direction = command[3:].strip()

            if direction in ["north", "south", "east", "west"]:
                current_room = move_player(current_room, direction)
            else:
                print("Invalid direction. Please try again.")

        # Process item collection commands.
        elif command.startswith("get "):
            requested_item = command[4:].strip()

            if "item" in rooms[current_room]:
                room_item = rooms[current_room]["item"]

                if requested_item == room_item.lower():
                    get_item(current_room, inventory)
                else:
                    print("That item is not in this room.")
            else:
                print("There is no item to collect here.")

        else:
            print("Invalid command. Please try again.")

    # Check whether the player collected all six security tools.
    if len(inventory) == 6:
        print("\nCongratulations! You collected all six security tools!")
        print("You defeated Shadow and protected the company network!")
        print("YOU WIN!")
    else:
        print("\nOh no! You entered the Hacker's Hideout without all six tools.")
        print("Shadow has defeated you. GAME OVER!")


# Start the game.
if __name__ == "__main__":
    main()

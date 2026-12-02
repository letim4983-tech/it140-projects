
# Author: Leticia Marquez
# IT 140 - Module Six Milestone
# Moving Between Rooms
# This program allows the player to move between rooms
# in a simplified dragon text-based game.

# Dictionary linking each room to its available directions.
rooms = {
    "Great Hall": {"south": "Bedroom"},
    "Bedroom": {"north": "Great Hall", "east": "Cellar"},
    "Cellar": {"west": "Bedroom"}
}

# Set the player's starting room.
current_room = "Great Hall"

# Display the game instructions.
print("Welcome to the Dragon Text Game!")
print("Move commands: go north, go south, go east, go west")
print("Type 'exit' to end the game.")

# Continue gameplay until the player chooses to exit.
while current_room != "exit":

    # Display the player's current location.
    print("\nYou are in the", current_room)

    # Get and normalize the player's command.
    command = input("Enter your command: ").strip().lower()
    words = command.split()

    # Check whether the player wants to exit.
    if command == "exit":
        current_room = "exit"

    # Validate the format of a movement command.
    elif len(words) == 2 and words[0] == "go":
        direction = words[1]

        # Move only if the direction exists in the current room.
        if direction in rooms[current_room]:
            current_room = rooms[current_room][direction]
        else:
            print("You cannot go that way!")

    # Handle invalid commands.
    else:
        print("Invalid command! Please enter a valid move or exit.")

# Display a message when the gameplay loop ends.
print("Thank you for playing!")

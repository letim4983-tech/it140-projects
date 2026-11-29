
# IT 140 Module Six Milestone
# Simplified Dragon Text Game

# A dictionary that links each room to other rooms.
rooms = {
    'Great Hall': {'south': 'Bedroom'},
    'Bedroom': {'north': 'Great Hall', 'east': 'Cellar'},
    'Cellar': {'west': 'Bedroom'}
}

# Set the player's starting room.
current_room = 'Great Hall'

# Display the game instructions.
print('Welcome to the Dragon Text Game!')
print('Commands: go north, go south, go east, go west, or exit.')

# Continue playing until the player enters exit.
while current_room != 'exit':
    # Display the player's current room.
    print('\nYou are in the', current_room)

    # Get the player's command.
    command = input('Enter your command: ').strip().lower()

    # Check if the player wants to exit.
    if command == 'exit':
        current_room = 'exit'

    # Check if the player entered a movement command.
    elif command.startswith('go '):
        direction = command[3:].strip()

        # Validate the direction and move to the next room.
        if direction in rooms[current_room]:
            current_room = rooms[current_room][direction]
        else:
            print('Invalid direction. You cannot go that way.')

    # Display an error for an invalid command.
    else:
        print('Invalid command. Enter go followed by a direction, or exit.')

# Display a closing message when the game ends.
print('Thank you for playing!')

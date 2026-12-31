rooms = ['Dirty', 'Dirty']
position = 0

print("Initial State:", rooms)

while 'Dirty' in rooms:

    if rooms[position] == 'Dirty':
        print("Cleaning Room", position + 1)
        rooms[position] = 'Clean'

    else:
        print("Moving to next room")
        position = 1 - position

print("Final State:", rooms)
print("All rooms are clean!")

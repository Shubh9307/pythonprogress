alive_avengers = []
dead_avengers = []

n = int(input("Enter no of Avengers: "))

for i in range(n):
    name = input("Enter Avenger name: ")
    status = input("Is this Avenger alive or dead? ").lower()
    
    if status == "alive":
        alive_avengers.append(name)
    elif status == "dead":
        dead_avengers.append(name)

print("\nAlive Avengers count:", len(alive_avengers))
print("Alive Avengers:", alive_avengers)

print("\nDead Avengers count:", len(dead_avengers))
print("Dead Avengers:", dead_avengers)


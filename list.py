# Step 1: Create the initial Justice League list
justice_league = ["Superman", "Batman", "Wonder Woman", "Flash", "Aquaman", "Green Lantern"]

# Display initial list
print("Initial List:", justice_league)

# 1. Calculate number of members
print("Number of members:", len(justice_league))


# 2. Add Batgirl and Nightwing to the list
justice_league.append("Batgirl")
justice_league.append("Nightwing")

print("After adding Batgirl and Nightwing:", justice_league)


# 3. Move Wonder Woman to the beginning (make her leader)
justice_league.remove("Wonder Woman")     # Remove from current position
justice_league.insert(0, "Wonder Woman")  # Insert at index 0

print("After making Wonder Woman leader:", justice_league)


# 4. Separate Aquaman and Flash
# Move Green Lantern between Aquaman and Flash
justice_league.remove("Green Lantern")    # Remove Green Lantern
aquaman_index = justice_league.index("Aquaman")  # Find Aquaman's index
justice_league.insert(aquaman_index + 1, "Green Lantern")  # Insert after Aquaman

print("After separating Aquaman and Flash:", justice_league)


# 5. Replace entire team with new members
justice_league = ["Cyborg", "Shazam", "Hawkgirl", "Martian Manhunter", "Green Arrow"]

print("New Team:", justice_league)


# 6. Sort the team alphabetically
justice_league.sort()

print("Sorted Team:", justice_league)

# The hero at index 0 becomes the new leader
print("New Leader:", justice_league[0])
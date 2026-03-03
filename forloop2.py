total_jumping_jacks = 100
completed = 0

for i in range(10, total_jumping_jacks + 1, 10):
    completed += 10
    print("\nYou completed", completed, "jumping jacks.")

    if completed == total_jumping_jacks:
        print("Congratulations! You completed the workout.")
        break

    tired = input("Are you tired? (yes/y or no/n): ").lower()

    if tired == "yes" or tired == "y":
        skip = input("Do you want to skip the remaining sets? (yes/y or no/n): ").lower()
        if skip == "yes" or skip == "y":
            print("You completed a total of", completed, "jumping jacks.")
            break
        else:
            remaining = total_jumping_jacks - completed
            print(remaining, "jumping jacks remaining.")
    else:
        remaining = total_jumping_jacks - completed
        print(remaining, "jumping jacks remaining.")

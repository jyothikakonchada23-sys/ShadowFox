# List of friends' names
friends = ["Jyothika", "Aditya", "Sneha", "Rohit", "Ananya"]

# Create a list of tuples (name, length of name)
friends_with_length = [(name, len(name)) for name in friends]

# Print the result
print("Friends with name lengths:", friends_with_length)
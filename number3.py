# Given values
distance = 490        # in meters
time_minutes = 7      # in minutes

# Convert time to seconds
time_seconds = time_minutes * 60

# Calculate speed in meters per second
speed_mps = distance / time_seconds

# Print speed without decimal point
print("Speed (m/s):", round(speed_mps))
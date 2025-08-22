# Create the two sets of two guest lists
set1 = {'A', 'B', 'C', 'D', 'E'}
set2 = {'B', 'D', 'V', 'X', 'Y', 'Z'}

# Find intersection of two sets (common elements)
union = set1.intersection(set2)

# Converting set into list
total_guests = list(union)

print("Total guests to be invited in party are:", len(total_guests))
print("Guest List :", total_guests)
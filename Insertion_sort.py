list = [6,2,12,10,3,19,26]

for i in range(1,len(list)):
    key = list[i]
    j = i - 1 # previous elements before key
    while key < list[j] and j >= 0:
        list[j + 1] = list[j]
        j = j - 1
    list[j + 1 ] = key

#descending

list = [6,2,12,10,3,19,26]

for i in range(1,len(list)):
    key = list[i]
    j = i - 1 # previous elements before key
    while key > list[j] and j >= 0:
        list[j + 1] = list[j]
        j = j - 1
    list[j + 1 ] = key
print(list)


# Step 1- Assume the second item is the key (the first one is sorted)
# Step 2- Compare the key with all the previous elements before it.
# Step 3- Shift all values greater than the key to right.
# Step 4- Insert the key in the current position.
# Step 5- Make the key as the next_element of the original list.
# Step 6- Repeat steps two to five until all the elements in the original list are scanned.
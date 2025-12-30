blocks = int(input("Enter the number of blocks: "))

height = 0
inlayer = 1

while inlayer <= blocks:
    blocks -= inlayer
    height += 1
    inlayer += 1

print("The height of the pyramid:", height)

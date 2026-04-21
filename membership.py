t = tuple(input("Enter elements: ").split())
x = input("Enter the element which is you found: ")

if x in t:
    print("Found")
else:
    print("Not Found")
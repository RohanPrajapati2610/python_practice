inventory=["apples","bananas","oranges","grapes"]
inventory.append("strawberries")
inventory.remove("bananas")
item="oranges"
if item in inventory:
    print(f"{item} are in stock")
else:
    print(f"{item} are out of stock")

print("inventory list")
for item in inventory:
    print(f"-{item}")
total_rent = float(input("Enter the total rent = "))
food = float(input("Enter the total food charges = "))
water = float(input("Enter the total water charges = "))
elec_charges = float(input("Enter the total electricity charges = "))
persons = int(input("Enter the number of people living in the room = "))
total_amount = (total_rent + food + water + elec_charges) / persons
print(f"Each person will pay = {total_amount:.2f}")
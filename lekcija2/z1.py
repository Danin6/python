loyalty_members = {"Alice","Bob","Charlie"}

name1 = "Bob"
name2 = "Jake"

if name1 in loyalty_members:
    print(name1, "is not loyalty member and gets discount and benefits")
else:
    print(name1, "is not a loyalty member")

if name2 in loyalty_members:
    print(name2, "is a loyalty member and gets discounts and benefits")
else:
    print(name2, "is not a loyalty member")
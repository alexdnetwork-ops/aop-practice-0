b3 = int(input("біт b3 (0 або 1): "))
b2 = int(input("біт b2 (0 або 1): "))
b1 = int(input("біт b1 (0 або 1): "))
b0 = int(input("біт b0 (0 або 1): "))

decimal = (((b3 * 2 + b2) * 2 + b1) * 2 + b0)

print("Десяткове число:", decimal)

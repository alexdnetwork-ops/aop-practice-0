READ = 1
WRITE = 2
EXECUTE = 4

user_permissions = 0

print("\nПочатковий стан прав:")
print("Десятковий формат:", user_permissions)
print("Двійковий формат:", bin(user_permissions))

#Надаємо права READ та WRITE
user_permissions = user_permissions | READ | WRITE

print("\nНадано READ та WRITE:")
print("Десятковий формат:", user_permissions)
print("Двійковий формат:", bin(user_permissions))

#Перевіряємо право EXECUTE
can_execute = (user_permissions & EXECUTE) != 0

print("\nПеревірка права EXECUTE:")
print("Десятковий формат:", user_permissions)
print("Двійковий формат:", bin(user_permissions))
print("Результат перевірки:", can_execute)

#Вилучаємо WRITE
user_permissions = user_permissions & ~WRITE

print("\nПісля вилучення WRITE:")
print("Десятковий формат:", user_permissions)
print("Двійковий формат:", bin(user_permissions))

#Перемикання права READ
user_permissions = user_permissions ^ READ

print("\nПісля перемикання READ:")
print("Десятковий формат:", user_permissions)
print("Двійковий формат:", bin(user_permissions))

# n = int(input("Sisesta arv 1 - 9: "))
# if 1 <= n <= 9:
#     loom=("^---^( o o )! = !/)")
    
#     for i in range(n):
#         print(loom)
# else:
#     print("arv peab olema 1 - 9")

n = int(input("Sisesta astme näitaja: "))

otsin = n * 100
a = 1

print(f"naturaalarvude astmed {n}. astmed, mis ei ületa {otsin}:")

while a ** n <= otsin:
    print(a ** n)
    a += 1
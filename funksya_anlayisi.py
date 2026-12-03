
print(7+5)
"""
funksiyalar parametrine gore: parametrli ve parametrsiz
qiymet qaytarmagina gore: qiymet qaytaran ve qiymet qaytarmayan
"""

# 1. bu funksiya qiymet qaytarmayan parametrli funksiyadir
def cemleme(a = 1, b = 1):  # bu funksiyanin yaradılmasidir
    print(a+b)

cemleme(6, 9)  # bu funksiyanin cagirilmasidir
cemleme(-78, 25)
cemleme(10)
# cemleme(10, 6, 25)

def sum_list(g):
    cem = 0
    for i in g:
        cem += i
    print(cem)

lst1 = [5, 7, 6, -4, 10]
sum_list(lst1)

# 2. qiymet qaytarmayan parametrsiz funksiya
def salamlama():
    print("salam")

salamlama()

# 3. parametrsiz qiymet qaytaran funksiya
def reqem_oturen():
    return 5

a = 7 * reqem_oturen()
print(a)

def araliq_cem():
    cem = 0
    for i in range(11):
        cem += 1
    return cem

print(araliq_cem())

# 4. parametirli qimet qaytaran funksya
def ededin_kvadrati(eded):
    c = eded ** 2
    return c
    number = int(input("bir eded daxil edin: "))
    a = ededin_kvadrati(number)
    print(a + 5)
    print(a +15)

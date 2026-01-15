
products = ['banan', 'olma', 'kivi']

while True:
    user_text = input("Komandadlardan brini kiriting: ")
    if user_text.lower() == "stop":
        break
    if len(user_text.split(' ')) == 2 :
     comman, product = user_text.split(' ')
     if comman.lower() == 'add':
        if product in products:
            print(f"{product} bor spiskada {products}")
        else:
            products.append(product)
            print(f"Product qoshildi {products}")
     elif comman.lower() == 'delete':
         if product in products:
             products.remove(product)
             print(f"Product {product} o'chirildi {products}dan!")
         else:
             print(f"Bu {product} shundog'ama yo'q edi! ")
     elif comman.lower() == 'search':
        if product in products:
            print(f"{product} topildi! {products}")
        else:
            print("Topilmadi")
     elif comman.lower() == 'clear':
         if product in products:
             product.clear()
             print(f"Ro'yhat o'chirildi {products}")
         else:
             print("bunday ro'yhat yo'q")
     break


print("Task 1")

a = [1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89]
print("Berilgan sonlar:",a)
print("5gacha bo'lgan sonlar:",a [:5])
print("5dan katta sonlar: ",a [5:89])



print("Task 2")

num = input("Bir nechta sonlar kriting (qo'shuv): ").split("+")
yeindi=[]
for i in num:
    yeindi.append(int(i))
print(sum(yeindi))

print("Task 3")

c = input("Bir nechta sonlar kriting: ").split()
nun = []
for i in c:
 nun.append(int(i))



h = (max(nun))
x = (len(c))
k = h / x
print(k)

print("Standart task 1")
grades = {
    "A": 4.0,
    "A-": 3.7,
    "B+": 3.3,
    "B": 3.0,
    "B-": 2.7,
    "C+": 2.3,
    "C": 2.0,
    "C-": 1.7,
    "D": 1.0,
    "F": 0.0
}
o = input("Harflarni kriting: ").split()
har = []
for grade in o:
   har.append(grades[grade])

l = sum(har)
m = len(har)
yig = l / m
print("O'rtacha baho: ",yig)

print("Standart task 2")
raqamlar = [1, 2, 3, 4, 5, 6, 7]
for i in raqamlar:
       print("Javob: ", (i**2))

print("Pro tast 2")
yoo = input("So'zlarni kriting: ").split()
sozlar =[]

for i in yoo:
    if i not in sozlar:
        sozlar.append(i)





print(sozlar)
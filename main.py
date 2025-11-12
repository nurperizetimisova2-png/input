#name = 'nurperi'    
#age = 19             
#height = 1.66       
#is_school_girl = False      

#word = "Жизнь преподносит мандарины" 

#int - целые числа  
#age = 19
#year = 2006
#month = 10

#x = 55
#y = 25

#print(x + y) #80
#rint(x - y) #30
#print(x * y) #1375
#print(x % y) #5
#print(x / y) #2.2
#print(x // y) #2
#print(x ** y) #322

#задание 1
#number = int(input("число пользователя")) 
#if number > 0:
  #  print("положительный")
#elif number > 0:
    #print("отрицательный")
#else:
  #  print("ноль")



#import random
#quotes = ["океан любви.", "такси делюкс.","би пай","жизнь преподносит мандарины","учи языки","базовый минимум","if i had a tail","cat","you cute","i see red",
       # "free palisten","i love you...","❤️","🫠","la maritza don","wonder girls rewind"]
#print(random.choice(quotes))

#задание 2
#password = 123
#password = int(input ("вход в систему:"))
#if password == 123:
   # print("доступ разрешен")
#else :
   # print("доступ запрешен")

#задание 3
#grade1 = int(input("оценка пользователя 1:"))
#grade2 = int(input("оценка пользователя 2:"))
#grade3 = int(input("оценка пользователя 3:"))
#if grade >= 90: 
  #  print("отлично")
#elif grade >= 75:
  #  print("хорошо")
#elif grade >= 60:
  #  print("удовлетварительно")
#else:
  #  print("попробуй еще раз")

#for i in range(20):
    #if i == 5 or i == 10:
    # continue
    #print(i)

#задание 2
#number = int(input("введите число:"))
#for i in range(1,11):
   # print(f"{number}*{i} = {number*i})

#калькулятор  
#while True : print(eval(input(">>>")))

#import calendar
#yy = 2025
#mm = 11
#print(calendar.month(yy,mm))

#задание 1
#name = "нурпери"
#age = 19
#hight = 1.67
#is_student_girl = True

#задание 2
#x = 15
#y = 5
#print(x + y)
#print(x - y)
#print(x * y)
#print(x / y)
#print(x // y)
#print(x % y)

#задание 4
#a = int(input("введите купюру :"))
#b = int(input("введите купюру :"))
#c = int(input("введите купюру :"))
#print(a + b + c)

#задание 3
#age = int(input("введите возраст :"))
#if age <= 7:
  #  print("дошкольник")
#elif age <=17:#
 #   print("школьник ")
#elif age <=22:
  #  print("студент")
#else :
  #  print("взрослый")

#login = "admin"
#pussword = 1234
#login = str(input("введите логин :"))
#pussword = int(input("введите пароль :"))
#if login == "admin":
  #  print("доступ разрешен")
#if pussword == 1234 :
   # print("доступ разрешен")
#else :
    #print("доступ запрешен")

#num = int(input("введите число :"))
#for i in range(1,11):
   # print(f"{num}*{i} = {num * i}")

#кансолбный мини магазин 
#name = str(input("имя пользователя : "))
#age = int(input("возраст пользователя :"))
#if age >= 12:
   # print("доступ разрешон!")
#else:
    #print("доступ запрешен !!")
   # exit()
#print("Добро пожаловать, ", name )
#a = "1:кекс-65c"
#b = "2:булочка с изюмом-70c"
#c = "3:круосан-80c"
#print("наши сладости:")
#products = [a, b, c]
#for i in products:
   # print(i)
#products = str(input("введите товар:"))
#if products < a:
    #print(a)
#elif products < b:
   # print(b)
#elif products < c:
    #print(c)
#payment = str(input("Способ оплаты:"))
#x = "карта"
#y = "наличные"
#if payment <= x:
    #print(input("введите номер карты:"))
    #input("оплатить товар:")
#if x == True:
     # print("Спасибо за покупку!")
#elif y >= y:
    #print("спасибо за покупку !")
#else :
    #print("покупка не выполнена")

#sities = ["Bishkek","Osh","Naryn"]
#sities.append("Karakol")
#sities.remove("Osh")
#print(sities)

#numbers = (10,20,30,40)
#print(numbers[3])

#numbers = {1,2,2,3,4,4,5}
#print(numbers)

#user = {"name":"Nurperi",
    #    "age":17}
#user["country"] = "Kyrgyzstan"
#user["age"] = 18
#print(user)



age = int(input("Enter your age:"))
if age > 15:
    print("Access granfed 🕊️")
elif age < 15:
    print("Access denied")
    exit(False)
Language1 = "1 - Кыргызский"
Language2 = "2 - Русский"
Language3 = "3 - English"
Language = [Language1,Language2,Language3]
for i0 in Language:
    print(i0)
Language4 = str(input("Choose a language:"))
if Language4 <= Language1:
    print("NuNu🕊️ - Ар бир тыйынга кам коргон банк !")
elif Language4 <= Language2:
    print("NuNu🕊️ - Надежность в каждой мелочи!")
elif Language4 <= Language3:
    print("NuNu🕊️ - Reliability in Every Detail!")
a = "NuNu🕊️"
if Language4 < Language1:
    name1 = str(input("Толук аты-жону :"))
elif Language4 < Language2:
    name2 = str(input("ФИО :"))
elif Language4 < Language3:
    name3 = str(input("Full name :"))
b = "NuNU🕊️"
if Language4 < Language1:
    Date1 = input("Туулган күнү :")
elif Language4 < Language2:
    Date2 = input("дата рождения :")
elif Language4 < Language3:
    Date3 =input("Date of Birth :")
c =" NuNu🕊️"
if Language4 < Language1:
    pin1 = int(input("Жеке идентификациялык номери :"))
elif Language4 < Language2:
    pin2 = int (input("Персональный идентификационный номер :"))
elif Language4 < Language3:
    pin3 = int(input("Personal Identification Number  :"))
d = "NuNu🕊️"
if Language4 < Language1:
    number1 = int(input("Уюлдук телефон номери :"))
elif Language4 < Language2:
    number2 = int(input("Номер телофона :"))
elif Language4 < Language3:
    number3 = int(input("Mobile Phone Number :"))
e = "NuNu🕊️"
if Language4 < Language1:
    login1 = input("Электрондук почта (эгер бар болсо) :")
elif Language4 < Language2:
    login2 = input("Электронная почта (если есть) :")
elif Language4 < Language3:
    login3 = input("Email Address (if available) :")
f = " NuNu🕊️"
if Language4 < Language1:
    ad1 = input("Жашаган дареги :")
elif Language4 < Language2:
    ad2 = input("Адрес проживания :")
elif Language4 < Language3:
    ad3 = input("Residential Address :")
g = "NuNu🕊️"
if Language4 < Language1:
    print("NuNu🕊️ - сиздин жеке маалыматтарыңызды иштелип жатат!")
elif Language4 < Language2:
    print("NuNu🕊️ - обрабатывает ваши данные !")
elif Language4 < Language3:
    print("NuNu🕊️ - processes your personal data!")
h = "NuNu🕊️"
if Language4 < Language1:
    user1 = ["Толук аты-жону :",name1,
             "Туулган күнү :", Date1,
             "Жеке идентификациялык номери :",pin1,
             "Уюлдук телефон номери :",number1,
             "Электрондук почта (эгер бар болсо) :",login1,
             "Жашаган дареги :",ad1]
    for i1 in user1:
     print(i1)
elif Language4 < Language2:
    user2 = ["ФИО :",name2,
            "дата рождения :",Date2,
            "Персональный идентификационный номер :",pin2,
            "Номер телофона :",number2,
             "Электронная почта (если есть) :",login2,
             "Адрус проживания :",ad2]
    for i2 in user2:
       print(i2)
elif Language4 < Language3:
    user3 = ["Full name :",name3,
              "Date of Birth :",Date3,
              "Personal Identification Number  :",pin3,
              "Mobile Phone Number :",number3,
              "Email Address (if available) :",login3,
               "Residential Address :",ad3]
    for i3 in user3:
        print(i3)
i = "NuNu🕊️"
if Language4 < Language1:
     a1 = str(input("Суранабыз, жеке маалыматтарыңызды так жана туура киргизгениңизге ынаныңыз :"))
elif Language4 < Language2 :
     a2 = str(input("Удостоверьтесь, что ваши данные правильны :"))
elif Language4 < Language3 :
    a3 = str(input("Please make sure your personal information is accurate and correct :"))
import random
quotes = ["121236", "987898.","35467","09384","038474",]
print("Pin code:",random.choice(quotes))


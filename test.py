# print("Hi Kristina")

# print('Python')
# print("Python")

# print('Я', 'учусь', 'программировать', 'на', 'Python!')

# print('Какой хороший день!')
# print()
# print('Работать мне не лень!')


# print('Как тебя зовут?')     # вывод текста

# print('Привет,', input())    # ввод текста и вывод текста

# variable_name = input()
# print('
# 
#Вы ввели текст:', variable_name)


#print(привет, input)
#input=Тимур
#print(привет,input)
#input=Гвидо





#print('Как тебя зовут?')
#name = input()

#
# print('сколько тебе лет?')
#age = input()


#print('какое у тебя хобби?')
#hobby = input()


#print('Привет тебя зовут', name)
#print('Вам', age, "лет")
#print('Ваше хобби', hobby)



#print('Какой язык программирования ты изучаешь?')

#language = input()



#print(language, '- отличный выбор!')



#print(привет, input)
#nput=('Тимур')
#print(привет,input)
#input=('Гвидо')


#print('31', '12', '2019', sep='/')


#print('БЕСКОНЕЧНОСТЬ_НЕ_ПРЕДЕЛ!')



#print('БЕСКОНЕЧНОСТЬ_НЕ_ПРЕДЕЛ', end='')
#print('!')


#print('БЕСКОНЕЧНОСТЬ_', 'НЕ_', 'ПРЕДЕЛ!', sep='', end=''


#print('БЕСКОНЕЧНОСТЬ', 'НЕ', 'ПРЕДЕЛ', '!', sep='_')


#language = 'Python'
#language = 'Pascal'
#print(langu              


#a = 15 // (16 % 7)
#b = 34 % a * 5 - 29 % 5 * 2
#print(a + b)


#a = 82 // 3**2 % 7
#print(a)


#for i in range(4):
   # j = i + 1
#    print(i, j)


# for i in range(27):
#     j = i + 1
#     print(i)

# print(j)


# total = 0
# for i in range(10):
#     total = total + i
#     if i == 9:
#         total = 1

# print(total)

# name = input()
# while len(name) > 5
#     print(name)
#     name = input()

# nikname = input()
# flag = True

# while flag:
    
#     if '_' not in nikname:
#         print(nikname)
#         flag = False
#     else:
#          nikname = input()   

# result = 0
# for i in range(10):
#     if i % 2 == 0:
#         continue
#     result += i

# print(result)


# for i in range(2):
#     for j in range(3):
#         print('C' * i + '+' * j)


# for i in range(1, 2):
#     print(i * 'C')

#     for j in range(2, 4):
#         print(j * '♨️')

#     for k in range(3, 1, -1):
#         print(k * '🐳')

# print('#')


# for i in range(1, 3):
#     for j in range(1, 3):
#         print(i * '🐍' + j * '🐝')

#     print(i * '🦀') 



# for i in range(2):
#     print(i, end='*')
#     for j in range(2):
#         print('/', end='+')



# for i in range(2):
#     for j in range(2):
#         print('*', end='#')

#     for k in range(3):
#         print('%', end='&')

#     print()


 

# n = int(input())


# for i in range(1, n+1):
#     count = 0
#     for j in range(1, n+1):
        
#         if i % j == 0:
            
#             count += 1
      
#     print(i, count * '+')


 

#binary = [str(i) + str(j) for i in range(2) for j in range(2)]
#print(binary)



#import random

#num = random.randint(1, 100)

#print('Добро пожаловать в числовую угадайку')
#def is_valid(s):
#   if s.isdigit():
#      n = int(s)
#        if 1 <= n <= 100:
#            return True
#       else:
#            return False
    
#while True:
#    print('Введите целое число от 1 до 100')
#    s = input()

#    if not is_valid(s):
#        print('А может быть все-таки введем целое число от 1 до 100?')
    #     continue

    # s = int(s)
        
    # if s < num:
    #     print('Ваше число меньше загаданного, попробуйте еще разок')
    # elif s > num:
    #     print('Ваше число больше загаданного, попробуйте еще разок')
    # else:
    #     print('Вы угадали, поздравляем!')
    #     print('Спасибо, что играли в числовую угадайку. Еще увидимся...')




# import random

# answer = ['Бесспорно', 'Предрешено', 'Никаких сомнений', 'Определённо да', 'Можешь быть уверен в этом', 'Мне кажется - да',
# 'Вероятнее всего', 'Хорошие перспективы', 'Знаки говорят - да', 'Да', 'Пока неясно, попробуй снова', 'Спроси позже',
# 'Лучше не рассказывать', 'Сейчас нельзя предсказать', 'Сконцентрируйся и спроси опять', 'Даже не думай', 'Мой ответ - нет',
# 'По моим данным - нет', 'Перспективы не очень хорошие', 'Весьма сомнительно']

# print('Привет Мир, я магический шар, и я знаю ответ на любой твой вопрос.')
# name = input('Как вас зовут?')
# print('Привет', name)

# s = input('Что вы хотите узнать?')
# print(random.choice(answer))

# q = input('Хотите ли вы задать еще вопрос?')
# if q == 'нет':
#     print('Возвращайся, если возникнут вопросы!')
# else:
#     s = input('Что вы хотите узнать?')
#     print(random.choice(answer))



# import random

# digits = '0123456789'
# lowercase_letters = 'abcdefghijklmnopqrstuvwxyz'
# uppercase_letters = 'ABCDEFGHIJKLMNOPQRSTUVWXY'
# punctuation = '!#$%&*+-=?@^_'
# chars = ''





# def generate_password(length, chars):
#     password = ''
#     for i in range(length):
#         password += random.choice(chars)
#     return password


# colPw = int(input('Укажите количество паролей для генерации:'))
# length = int(input('Укажите длину одного пароля:'))
# numbers = input("Включать ли цифры 0123456789?")
# upper_chars = input("Включать ли прописные буквы ABCDEFGHIJKLMNOPQRSTUVWXYZ?")
# low_chars = input("Включать ли строчные буквы abcdefghijklmnopqrstuvwxyz?")
# symb = input("Включать ли символы !#$%&*+-=?@^_?")
# iskl = input('Исключать символы il1Lo0O?')

# if numbers.lower() == "да":
#     chars += digits
# if upper_chars.lower() == "да":
#     chars += uppercase_letters
# if low_chars.lower() == "да":
#     chars += lowercase_letters
# if symb.lower() == "да":
#     chars += punctuation
# if iskl.lower() == "нет":
#     chars += 'il1Lo0O'

    
       



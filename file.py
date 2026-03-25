import os

path = os.path.normpath("school")
os.mkdir(path)
file = "C:/Users/User/Desktop/school/lesson.txt"
file = open(file, "w")
file.write("Я вивчаю Python\nРобота з файлами цікава")
file.close()
print("Файл створенно!")

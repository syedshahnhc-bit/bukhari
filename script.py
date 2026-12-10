with open("students.txt", "w") as file:
       file.write("Alice\n")
       file.write("Bob\n")
       file.write("Charlie\n")
print("Student records saved successfully!")
 #w - write : It will erase the previous data from the file and replace with the new data
#r - read: it will just read the data of the file
#a- appemd: it appends the new data keeping the original data intact
with open("students.txt", "r") as file:
       content = file.read()
print("Student Records:")
print(content)

with open("students.txt", "a") as file:
      file.write("David\n")
      file.write("Emma\n")
print("New student records added!")

with open("students.txt", "a") as file:
      file.write("Day\n")
      file.write("Hex\n")
print("New student records added!")

with open("students.txt", "r") as file:
       content = file.read()
print("Student Records:")
print(content)

with open("students.txt", "r") as file:
      students = file.readlines()
count = len(students)
print("Total number of students:", count)

students =["ali","bob","charlie"]
print(len(students))




try:
   with open("missing.txt", "r") as file:
        content = file.read()
   print(content)
except FileNotFoundError:
    print("Error: The requested file does not exist.")

try:
   with open("students.txt", "r") as file:
        content = file.read()
   print(content)
except FileNotFoundError:
    print("Error: The requested file does not exist.")
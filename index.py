num = int(input("Enter a number: "))
odd_list = [i for i in range(1, num+1) if i % 2 != 0]
even_list = [i for i in range(1, num+1) if i % 2 == 0]
print("Odd numbers:", odd_list)
print("Even numbers:", even_list)
fruits = ["apple", "banana", "mango", "orange", "grapes"]
updated_list = [fruit.capitalize() for fruit in fruits]
print("Original list:", fruits)
print("Updated list:", updated_list)
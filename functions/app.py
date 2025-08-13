print("Practice: Inner loops")
numbers = [2, 2, 2, 2, 5]

for x_count in numbers:
    result = ""
    for count in range(x_count):
        count = "x"
        result += count
    print(result)
print(f"--------------\n")

print("Practice: Finding the higher number in a list")

number_list = [2, 2, 4, 5, 8, 6, 1, 8]

def higher_number(number_list):
    higher_num = 0
    for num in number_list:
        if num > higher_num:
            higher_num = num
    return higher_num

print(higher_number(number_list))
print(f"--------------\n")

print("Practice: Remove the duplicates on a list")

def remove_dup(number_list):
    for num in number_list:
        if number_list.count(num) > 1:
            number_list.remove(num)
    return(number_list)

print(remove_dup(sorted(number_list)))
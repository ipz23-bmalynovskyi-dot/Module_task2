array = [7, 3, 5, 9, 11, 0, 12, 1, 12, 21, 22, 16, 13, 14, 18, 21, 19, 15, 17, 17]

BLUE = "\033[34m"
RESET = "\033[0m"

print(f"{BLUE}Масив 20 елементів:{RESET} {' '.join(map(str, array))}")

user_input = input(f"{BLUE}Введіть цілі числа c, d:{RESET} ")
c, d = map(int, user_input.split())

result = [x for x in array if c <= x <= d]

print(f"{BLUE}Елементи із інтервалу :{RESET} {' '.join(map(str, result))}")
print(f"{BLUE}Їх кількість:{RESET} {len(result)}")

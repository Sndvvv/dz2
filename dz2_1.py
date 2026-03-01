print('Введите количество Ваших элементов:'); size = int(input())
user_list = []
result = []
for i in range(size):
    print(f'Введите {i} элемент:')
    user_list.append(input())
print('Введите степень:'); power = int(input())
for el in user_list:
    if el.lstrip('-').isdigit():
        result.append(int(el)**power)
    else: result.append(el*power)
print(result)


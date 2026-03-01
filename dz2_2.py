dct = {1: 11, 2: 22, 3: 33, 4: 4, 5: 33, 6: 1}
set_keys = set(dct.keys())
set_value = set(dct.values())
result_set = set_keys.union(set_value)
print('Множество ключей: ', set_keys)
print('Множество значений: ', set_value)
print('Обьединение множеств; ', result_set)
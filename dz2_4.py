print('Введите строку')
sentence = input().lower().split()
dct = dict()
for word in sentence:
    if word in dct:
        dct[word] += 1
    else: dct.update({word: 1})
for keys, value in dct.items():
    print(f'{keys} : {value}')

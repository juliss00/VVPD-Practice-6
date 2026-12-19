import numpy as np


def print_matrix(mat):
  if mat is None:
    print('Массив еще не создан!')
    return
  print('\nТекущий двумерный массив:')
  print(mat)

def main():
    matrix = None
    rows = 0
    cols = 0

    while True:
        print('\n--- МЕНЮ ПРОГРАММЫ ---')
        print('1. Ввод размера массива')
        print('2. Создание массива')
        print('3. Просмотр созданного массива')
        print('4. Выполнение функций (Вариант 16)')
        print('5. Выход')

        choice = input('Выберите пункт меню: ')

        if choice == '1':
            rows = int(input('Введите количество строк (высота): '))  # запрос размеров массива у пользователя
            cols = int(input('Введите количество столбцов (ширина): '))
            print(f'Размер установлен: {rows}x{cols}')

        elif choice == '2':
            if rows == 0 or cols == 0:
                print('Сначала укажите размер массива (пункт 1)!')
                continue
            print('\nСоздание массива:')
            print('1. Вручную')
            print('2. Автоматически (случайные числа от 0 до 100)')
            print('3. Назад')
            sub_choice = input('Выберите способ: ')

            if sub_choice == '1':
                temp = []
                print('Вводите элементы построчно:')
                for i in range(rows):
                    row_elements = []
                    for j in range(cols):
                        val = int(input(f'Элемент [{i}][{j}]: '))
                        row_elements.append(val)
                    temp.append(row_elements)
                matrix = np.array(temp)
                print('Массив успешно создан вручную!')
            elif sub_choice == '2':
                matrix = np.random.randint(0, 101, size=(rows, cols))
                print('Массив успешно создан автоматически!')
            elif sub_choice == '3':
                continue
        elif choice == '3':
            print_matrix(matrix)

        elif choice == '4':
            if matrix is None:
                print('Сначала создайте массив (пункты 1 и 2)!')
                continue

            while True:

                print('--- ФУНКЦИИ (ВАРИАНТ 16) ---')
                print('а. Сумма элементов, имеющих оба нечетных индекса (Функция 4)')
                print('б. Сумма элементов каждого столбца и строки (Функция 6)')
                print('в. Сумма элементов выше главной диагонали (Функция 9)')
                print('г. Количество отрицательных элементов ниже главной диагонали(Функция 11)')
                print('д. Поменять местами первый и последний столбец (Функция 19)')
                print('е. Назад')

                func_choice = input('Выберите пункт (а-е): ').lower()
                # вычисление суммы элементов с нечетными индексами
                if func_choice == 'а':
                    s = 0
                    for i in range(matrix.shape[0]):
                        for j in range(matrix.shape[1]):
                            if i % 2 != 0 and j % 2 != 0:
                                s += matrix[i, j]
                    if s == 0:
                        print('Сумма элементов равна нулю.')
                    else:
                        print(f'Результат: сумма элементов с нечетными индексами = {s}')

                elif func_choice == 'б':
                    row_sums = np.sum(matrix, axis=1)
                    col_sums = np.sum(matrix, axis=0)
                    print('Сумма элементов каждой строки:')
                    for i, total in enumerate(row_sums):
                        print(f'Строка {i + 1}: {total}')

                    print('Сумма элементов каждого столбца:')
                    for j, total in enumerate(col_sums):
                        print(f'Столбец {j + 1}: {total}')

                elif func_choice == 'в':
                    s = np.sum(np.triu(matrix, k=1))
                    print(f'Результат: сумма выше главной диагонали:')
                    print(f'Сумма элементов = {s}')

                elif func_choice == 'г':
                    lower_mat = np.tril(matrix, k=-1)
                    count = np.sum(lower_mat < 0)
                    print('Подсчет отрицательных элементов ниже главной диагонали:')
                    print(f'Количество отрицательных элементов = {count}')

                elif func_choice == 'д':
                    if matrix.shape[1] < 2:
                        print('В массиве меньше 2 столбцов, обмен невозможен.')
                    else:
                        mat_copy = matrix.copy()
                        mat_copy[:, [0, -1]] = mat_copy[:, [-1, 0]]
                        print('Обмен первого и последнего столбцов выполнен успешно!')
                        print('Новый вид массива:')
                        print(mat_copy)

                elif func_choice == 'е':
                    break
                else:
                    print('Неверный выбор.')

        elif choice == '5':
            print('Выход из программы.')
            break
        else:
            print('Неверный пункт меню.')

if __name__ == '__main__':
    main()
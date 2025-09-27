def bubble_sort(arr, reverse=False):
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if (arr[j] > arr[j + 1]) != reverse:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]

if __name__ == "__main__":
    numbers = list(map(int, input("Введите числа через пробел: ").split()))
    order = input("Сортировка по возрастанию (asc) или убыванию (desc) ? ").strip().lower()
    reverse = order == "desc"
    bubble_sort(numbers, reverse)
    print("Отсортированный список:", numbers)

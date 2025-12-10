def get_numbers():
    numbers = input(
        "MASUKAN ANGKA => Masukkan angka dengan spasi sebagai pemisah "
        "(gunakan titik '.' jika ingin menggunakan desimal): "
    )

    try:
        number_list = [float(numbers) for numbers in numbers.split()]
    except ValueError:
        raise ValueError("Masukkan angka dengan benar dan gunakan '.' untuk desimal.")

    if len(number_list) <= 1:
        raise ValueError("Harap masukkan lebih dari satu angka!")

    return number_list


def addition(numbers):
    result = numbers[0]
    for number in numbers[1:]:
        result += number
    return round(result, 2)


def subtraction(numbers):
    result = numbers[0]
    for number in numbers[1:]:
        result -= number
    return round(result, 2)


def multiplication(numbers):
    result = numbers[0]
    for number in numbers[1:]:
        result *= number
    return round(result, 2)


def division(numbers):
    result = numbers[0]
    try:
        for number in numbers[1:]:
            result /= number
    except ZeroDivisionError:
        raise ZeroDivisionError("Anda tidak bisa membagi bilangan dengan angka 0!")

    return round(result, 2)

import random
from PIL import Image

im = Image.open('images/monkey.jpg')

height = im.size[0]
width = im.size[1]
depth = len(im.getbands())
print("=== Информация об изображении ===")
print(f"Ширина: {width} пикселей")
print(f"Высота: {height} пикселей")
print(f"Глубина цвета: {depth}")

def grayscale(img):
    return img.convert('L')

def flip_vertical(img):
    return img.transpose(Image.FLIP_TOP_BOTTOM)

def flip_horizontal(img):
    return img.transpose(Image.FLIP_LEFT_RIGHT)


def add_random_square(img, color):
    square_size = min(width, height) // 10
    x = random.randint(0, width - square_size)
    y = random.randint(0, height - square_size)

    result = img.copy()

    for i in range(x, x + square_size):
        for j in range(y, y + square_size):
            if i < width and j < height:
                result.putpixel((i, j), color)

    return result


def choose_color():
    print("Доступные цвета:")
    print("1. Красный")
    print("2. Зеленый")
    print("3. Синий")
    print("4. Фиолетовый")

    a = input("Выберите цвет (1-4): ")

    if a == '1':
        return (255, 0, 0)
    elif a == '2':
        return (0, 255, 0)
    elif a == '3':
        return (0, 0, 255)
    elif a == '4':
        return (128, 0, 128)
    else:
        print("Неверный выбор, используется красный цвет по умолчанию")
        return (255, 0, 0)


def effects_menu(img):
    while True:
        print("=== ВЫБОР ЭФФЕКТА ===")
        print("1. Сделать изображение черно-белым")
        print("2. Отразить изображение по вертикальной оси")
        print("3. Отразить изображение по горизонтальной оси")
        print("4. Закрасить случайный квадрат изображения")

        choice = input("Выберите эффект (1-4): ")

        if choice == '1':
            return grayscale(img)
        elif choice == '2':
            return flip_vertical(img)
        elif choice == '3':
            return flip_horizontal(img)
        elif choice == '4':
            a = choose_color()
            return add_random_square(img, a)
        else:
            print("Неверный выбор! Попробуйте снова.")


def save_image(img):
    while True:
        filename = input("Введите имя файла для сохранения (например: image.png): ")

        if filename.strip() == "":
            print("Ошибка: Имя файла не может быть пустым!")
            continue
        if '.' not in filename:
            filename += '.png'
        try:
            img.save(filename)
            print(f"Изображение успешно сохранено как: {filename}")
            return True
        except Exception as e:
            print(f"Ошибка при сохранении: {e}")
            print("Попробуйте другое имя файла.")

while True:
        print("=== ГЛАВНОЕ МЕНЮ ===")
        print("1. Применить эффект")
        print("2. Сохранить изображение")
        print("3. Выйти")

        choice = input("Выберите действие (1-3): ")

        if choice == '1':
          im = effects_menu(im)
        elif choice == '2':
           im = save_image(im)
        elif choice == '3':
            print("До свидания!")
            break
        else:
            print("Неверный выбор! Попробуйте снова.")

import os
from PIL import Image

def convert_and_resize_images(input_folder, output_folder, base_name):
    # Создаем папки для сохранения изображений 1920x1080 и 800x600
    output_folder_1920 = os.path.join(output_folder, "1920x1080")
    output_folder_800 = os.path.join(output_folder, "800x600")

    os.makedirs(output_folder_1920, exist_ok=True)
    os.makedirs(output_folder_800, exist_ok=True)

    # Получаем список всех файлов в папке
    files = [f for f in os.listdir(input_folder) if f.endswith(".webp")]
    total_files = len(files)

    # Если файлов нет, выводим сообщение и завершаем работу
    if total_files == 0:
        print("Нет файлов формата .webp в указанной папке.")
        return

    print(f"Найдено {total_files} .webp файлов для обработки.")

    processed_count = 0

    for index, filename in enumerate(files, start=1):
        input_image_path = os.path.join(input_folder, filename)
        output_image_path_1920 = os.path.join(output_folder_1920, f"{base_name}_{index}_1920x1080.png")
        output_image_path_800 = os.path.join(output_folder_800, f"{base_name}_{index}_800x600.png")

        try:
            # Открываем изображение и проверяем его на битость
            image = Image.open(input_image_path)
            image.verify()  # Проверка на битость

            # Повторно открываем изображение для конвертации и изменения размера
            image = Image.open(input_image_path)

            # Масштабируем изображение до 1920x1080 и сохраняем
            image_1920 = image.resize((1920, 1080), Image.Resampling.LANCZOS)
            image_1920.save(output_image_path_1920, "PNG")

            # Масштабируем изображение до 800x600 и сохраняем
            image_800 = image.resize((800, 600), Image.Resampling.LANCZOS)
            image_800.save(output_image_path_800, "PNG")

            processed_count += 1
            print(f"Файл {filename} успешно сохранен как {output_image_path_1920} и {output_image_path_800}")

        except (IOError, SyntaxError) as e:
            print(f"Файл {filename} поврежден и не был обработан.")

    print(f"Обработка завершена. Успешно обработано {processed_count} из {total_files} файлов.")

if __name__ == "__main__":
    # Запрашиваем пути и имя для переименования файлов у пользователя
    input_folder = input("Введите путь к папке с .webp файлами: ")
    output_folder = input("Введите путь к папке для сохранения .png файлов: ")
    base_name = input("Введите базовое имя для переименования файлов (например, 'gorshok'): ")

    # Выполняем конвертацию и масштабирование
    convert_and_resize_images(input_folder, output_folder, base_name)

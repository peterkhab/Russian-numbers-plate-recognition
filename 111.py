import os
import json
import shutil
import random

# Путь к JSON файлу
json_file_path = 'C:\\Users\\habarov\\Downloads\\project.json'

# Папка с изображениями
images_folder = 'C:\\Users\\habarov\\Downloads\\project_images\\images'

# Папка для сортированных изображений
sorted_images_folder = 'C:\\Users\\habarov\\Downloads\\project_images\\sorted_images'

# Читаем JSON файл
with open(json_file_path, 'r', encoding='utf-8') as f:
    data = json.load(f)

# Создаем основную папку sorted_images, если её нет
if not os.path.exists(sorted_images_folder):
    os.makedirs(sorted_images_folder)

# Словарь для хранения путей к изображениям по типам стран
image_paths_by_country = {}

# Проходимся по каждому элементу в JSON
for item in data:
    # Получаем путь к изображению
    image_path = item.get('data', {}).get('image')
    if not image_path:
        continue  # Пропускаем элемент, если нет пути к изображению

    # Получаем страну
    annotations = item.get('annotations', [])
    if not annotations or not annotations[0].get('result'):
        continue  # Пропускаем элемент, если нет аннотаций или результатов

    result = annotations[0]['result']
    if not result or not result[0].get('value', {}).get('choices'):
        continue  # Пропускаем элемент, если нет данных о выборе страны

    country = result[0]['value']['choices'][0]

    # Извлекаем имя файла из пути
    filename = image_path.split('/')[-1]

    # Добавляем путь к изображению в словарь
    if country not in image_paths_by_country:
        image_paths_by_country[country] = []
    image_paths_by_country[country].append(os.path.join(images_folder, filename))

# Проходимся по всем странам и создаем соответствующие папки train/val
for country, image_paths in image_paths_by_country.items():
    country_folder = os.path.join(sorted_images_folder, country)
    train_folder = os.path.join(country_folder, 'train')
    val_folder = os.path.join(country_folder, 'val')

    # Создаем папки train и val для каждой страны
    os.makedirs(train_folder, exist_ok=True)
    os.makedirs(val_folder, exist_ok=True)

    # Разбиваем изображения на train (80%) и val (20%)
    random.shuffle(image_paths)
    split_index = int(len(image_paths) * 0.8)
    train_images = image_paths[:split_index]
    val_images = image_paths[split_index:]

    # Копируем изображения в соответствующие папки
    for img_path in train_images:
        if os.path.exists(img_path):  # Проверяем, существует ли файл
            shutil.copy(img_path, train_folder)
    for img_path in val_images:
        if os.path.exists(img_path):  # Проверяем, существует ли файл
            shutil.copy(img_path, val_folder)

print("Сортировка завершена!")
import os
import re
from transliterate import translit

def sanitize_filename(filename):
    """Транслитерирует и очищает имя файла для URL"""
    # Транслитерация кириллицы
    transliterated = translit(filename, 'ru', reversed=True)
    
    # Замена запрещённых символов
    sanitized = re.sub(r'[\s/+?=&%#@]', '-', transliterated)
    sanitized = re.sub(r'[^\w\-.]', '', sanitized)  # Удаление не-ASCII
    sanitized = re.sub(r'-+', '-', sanitized).strip('-')
    sanitized = re.sub(r'\.$', '', sanitized)
    
    return sanitized.lower()

def rename_files_in_directory(root_dir):
    """Рекурсивно переименовывает все файлы в директории"""
    for dirpath, dirnames, filenames in os.walk(root_dir, topdown=False):
        for filename in filenames:
            old_path = os.path.join(dirpath, filename)
            
            # Обрабатываем только имя файла (не путь)
            name, ext = os.path.splitext(filename)
            new_name = sanitize_filename(name) + ext.lower()  # Приводим расширение к lowercase
            
            new_path = os.path.join(dirpath, new_name)
            
            # Если имя не изменилось - пропускаем
            if old_path == new_path:
                continue
            
            # Проверяем, не существует ли уже файл с таким именем
            counter = 1
            while os.path.exists(new_path):
                new_name = f"{sanitize_filename(name)}-{counter}{ext.lower()}"
                new_path = os.path.join(dirpath, new_name)
                counter += 1
            
            # Переименовываем файл
            try:
                os.rename(old_path, new_path)
                print(f"Renamed: {old_path} -> {new_path}")
            except Exception as e:
                print(f"Error renaming {old_path}: {str(e)}")

if __name__ == "__main__":
    target_directory = input("Введите путь к директории: ").strip()
    
    if os.path.isdir(target_directory):
        print(f"Обработка файлов в: {target_directory}")
        rename_files_in_directory(target_directory)
        print("Готово!")
    else:
        print("Ошибка: указанная директория не существует")
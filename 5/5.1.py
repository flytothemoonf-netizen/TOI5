import random
import string
from pathlib import Path
def create_random_files(directory_name: str, count: int = 10):
    folder = Path(directory_name)
    folder.mkdir(exist_ok=True)
    created_files = []
    for _ in range(count):
        random_name = "".join(random.choices(string.ascii_letters + string.digits, k=8))
        filename = f"{random_name}.txt"
        file_path = folder / filename
        file_path.touch()
        created_files.append(file_path)
    print("Созданные файлы и их абсолютные пути:")
    for file in created_files:
        print(file.resolve())
create_random_files("random_files")
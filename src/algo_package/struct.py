import json
from dataclasses import dataclass

from pathlib import Path
from typing import Any

from algo_package.errors import ErrorDellElement


@dataclass()
class StructQueue:
    def __init__(self, name_file: str) -> None:
        self.queue: list[str | int] = []

        file: Path = Path(name_file)
        if file.is_file():
            with open(name_file, mode="r", encoding="utf8") as rfile:
                data = json.load(rfile)
                self.queue = data["queue"]

    def __add__(self, other: str | int):
        """Добавление элемент в конец очереди"""
        self.queue.append(other)
        return f"Успешно добавлен элемент {other} в конец"

    def dell_item(self) -> str:
        """Удаление первого элемента из очереди
        Raises:
            ErrorDellElement - попытка удалить элемент если очередь пустая"""
        if len(self.queue) == 0:
            raise ErrorDellElement("Такого элемента нет")

        dell_num = self.queue.pop(0)
        return f"Успешно удален элемент {dell_num}"

    def give_item(self) -> str:
        """Возвращает первый элемент
        Raises:
            IndexError - Попытка получить элемент если очередь пустая"""
        if len(self.queue) == 0:
            raise IndexError("Очередь пустая")

        return f"Первый элемент {self.queue[0]}"

    def __len__(self) -> int:
        """Возвращает длину очереди"""
        return len(self.queue)

    def __bool__(self) -> bool:
        """Возвращает True если очередь не пустая, False если очередь пустая"""
        return len(self.queue) > 0

    def write_file(self, name_file: str, data: dict[str, Any]) -> None:
        """Записывает изменения в файл"""
        with open(name_file, mode="w", encoding="utf8") as wfile:
            json.dump(data, wfile, ensure_ascii=False, indent=4)
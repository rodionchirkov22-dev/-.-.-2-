import doctest


class BookPhysical:
    def __init__(self, page_count: int, weight: float):
        """
        Создание и подготовка к работе объекта "Книга (физические характеристики)"

        :param page_count: Количество страниц в книге
        :param weight: Вес книги в граммах

        Примеры:
        >>> book = BookPhysical(500, 800.0)  # инициализация экземпляра класса
        """
        if not isinstance(page_count, int):
            raise TypeError("Количество страниц должно быть типа int")
        if page_count <= 0:
            raise ValueError("Количество страниц должно быть положительным числом")
        self.page_count = page_count

        if not isinstance(weight, (int, float)):
            raise TypeError("Вес книги должен быть типа int или float")
        if weight <= 0:
            raise ValueError("Вес книги должен быть положительным числом")
        self.weight = weight

    def is_thick_book(self) -> bool:
        """
        Функция которая проверяет является ли книга толстой

        :return: Является ли книга толстой (более 300 страниц)

        Примеры:
        >>> book = BookPhysical(500, 800.0)
        >>> book.is_thick_book()
        """
        ...

    def calculate_density(self) -> float:
        """
        Расчет плотности книги (вес на страницу)

        :return: Плотность книги в граммах на страницу

        Примеры:
        >>> book = BookPhysical(500, 800.0)
        >>> book.calculate_density()
        """
        ...


class BookContent:
    def __init__(self, title: str, author: str):
        """
        Создание и подготовка к работе объекта "Книга (содержание)"

        :param title: Название книги
        :param author: Автор книги

        Примеры:
        >>> book = BookContent("Война и мир", "Лев Толстой")  # инициализация экземпляра класса
        """
        if not isinstance(title, str):
            raise TypeError("Название книги должно быть типа str")
        if len(title.strip()) < 1:
            raise ValueError("Название книги не может быть пустым")
        self.title = title

        if not isinstance(author, str):
            raise TypeError("Автор книги должен быть типа str")
        if len(author.strip()) < 2:
            raise ValueError("Имя автора должно содержать минимум 2 символа")
        self.author = author

    def get_full_title(self) -> str:
        """
        Получение полного названия книги с указанием автора

        :return: Полное название книги в формате "Название - Автор"

        Примеры:
        >>> book = BookContent("Война и мир", "Лев Толстой")
        >>> book.get_full_title()
        """
        ...

    def is_classic_author(self) -> bool:
        """
        Проверка является ли автор классиком литературы

        :return: Является ли автор классиком

        Примеры:
        >>> book = BookContent("Война и мир", "Лев Толстой")
        >>> book.is_classic_author()
        """
        ...


class BookUsage:
    def __init__(self, reading_progress: float, bookmarks_count: int):
        """
        Создание и подготовка к работе объекта "Книга (использование)"

        :param reading_progress: Прогресс чтения в процентах (0-100)
        :param bookmarks_count: Количество закладок в книге

        Примеры:
        >>> book = BookUsage(75.5, 10)  # инициализация экземпляра класса
        """
        if not isinstance(reading_progress, (int, float)):
            raise TypeError("Прогресс чтения должен быть типа int или float")
        if reading_progress < 0 or reading_progress > 100:
            raise ValueError("Прогресс чтения должен быть в диапазоне от 0 до 100")
        self.reading_progress = reading_progress

        if not isinstance(bookmarks_count, int):
            raise TypeError("Количество закладок должно быть типа int")
        if bookmarks_count < 0:
            raise ValueError("Количество закладок не может быть отрицательным")
        self.bookmarks_count = bookmarks_count

    def add_bookmark(self) -> None:
        """
        Добавление закладки в книгу

        Примеры:
        >>> book = BookUsage(75.5, 10)
        >>> book.add_bookmark()
        """
        ...

    def calculate_remaining_pages(self, total_pages: int) -> int:
        """
        Расчет количества оставшихся страниц для чтения

        :param total_pages: Общее количество страниц в книге
        :return: Количество оставшихся страниц

        Примеры:
        >>> book = BookUsage(75.5, 10)
        >>> book.calculate_remaining_pages(500)
        """
        if not isinstance(total_pages, int):
            raise TypeError("Общее количество страниц должно быть типа int")
        if total_pages <= 0:
            raise ValueError("Общее количество страниц должно быть положительным числом")
        ...


if __name__ == "__main__":
    doctest.testmod()  # тестирование примеров, которые находятся в документации
import pytest
from main import BooksCollector

class TestBooksCollector:

    # 1. Проверка добавления двух книг (Исправленный шаблонный тест)
    def test_add_new_book_add_two_books(self):
        collector = BooksCollector()
        collector.add_new_book('Гордость и предубеждение и зомби')
        collector.add_new_book('Что делать, если ваш кот хочет вас убить')
        # Заменили get_books_rating() на существующий get_books_genre()
        assert len(collector.get_books_genre()) == 2

    # 2. Проверка добавления книги
    def test_add_new_book_add_one_book(self):
        collector = BooksCollector()
        collector.add_new_book('Гордость и предубеждение')
        assert 'Гордость и предубеждение' in collector.get_books_genre()

    # 3. Проверка, что нельзя добавить одну и ту же книгу дважды
    def test_add_new_book_double_add_not_possible(self):
        collector = BooksCollector()
        collector.add_new_book('Дюна')
        collector.add_new_book('Дюна')
        assert len(collector.get_books_genre()) == 1

    # 4. Проверка параметризации: граничные значения длины названия (1, 39, 40 символов)
    @pytest.mark.parametrize('name', [
        'A',
        'Б' * 39,
        'В' * 40
    ])
    def test_add_new_book_valid_length_success(self, name):
        collector = BooksCollector()
        collector.add_new_book(name)
        assert name in collector.get_books_genre()

    # 5. Проверка: нельзя добавить книгу с названием более 40 символов и пустую
    @pytest.mark.parametrize('name', [
        '',
        'Г' * 41
    ])
    def test_add_new_book_invalid_length_not_added(self, name):
        collector = BooksCollector()
        collector.add_new_book(name)
        assert name not in collector.get_books_genre()

    # 6. Проверка установки жанра книге
    def test_set_book_genre_set_existing_genre_success(self):
        collector = BooksCollector()
        collector.add_new_book('Дракула')
        collector.set_book_genre('Дракула', 'Ужасы')
        assert collector.get_book_genre('Дракула') == 'Ужасы'

    # 7. Проверка получения жанра книги по ее названию
    def test_get_book_genre_returns_correct_genre(self):
        collector = BooksCollector()
        collector.add_new_book('Оно')
        collector.set_book_genre('Оно', 'Ужасы')
        assert collector.get_book_genre('Оно') == 'Ужасы'

    # 8. Проверка вывода списка книг по конкретному жанру
    def test_get_books_with_specific_genre_returns_correct_list(self):
        collector = BooksCollector()
        collector.add_new_book('Шерлок Холмс')
        collector.set_book_genre('Шерлок Холмс', 'Детективы')
        assert 'Шерлок Холмс' in collector.get_books_with_specific_genre('Детективы')

    # 9. Проверка получения книг для детей (у которых нет возрастного ценза)
    def test_get_books_for_children_not_returns_age_rating_books(self):
        collector = BooksCollector()
        collector.add_new_book('Винни Пух')
        collector.set_book_genre('Винни Пух', 'Мультфильмы')
        collector.add_new_book('Чужой')
        collector.set_book_genre('Чужой', 'Ужасы')
        children_books = collector.get_books_for_children()
        assert 'Винни Пух' in children_books and 'Чужой' not in children_books

    # 10. Проверка добавления книги в избранное
    def test_add_book_to_favorites_add_one_book_success(self):
        collector = BooksCollector()
        collector.add_new_book('Русалочка')
        # Заменили add_book_to_favorites на add_book_in_favorites
        collector.add_book_in_favorites('Русалочка')
        assert 'Русалочка' in collector.get_list_of_favorites_books()

    # 11. Проверка удаления книги из избранного
    def test_delete_book_from_favorites_removes_correctly(self):
        collector = BooksCollector()
        collector.add_new_book('Аладдин')
        collector.add_book_in_favorites('Аладдин')
        # Исправили опечатку в имени книги 'Аладдин'
        collector.delete_book_from_favorites('Аладдин')
        assert 'Аладдин' not in collector.get_list_of_favorites_books()
"""P520: lint-content.py compares a book named in H with the library `book` column. Offline."""
import importlib.util
import os

HERE = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location('lint_content_book', os.path.join(HERE, '..', 'lint-content.py'))
lc = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(lc)

RIQAQ = 'The Book of Ar-Riqaq (Softening of The Hearts)'


def levels(line, book=''):
    return [f.level for f in lc.check_book_claim({'H': [(1, line)]}, book)]


def test_the_two_wrong_book_names_from_6491_fail():
    assert levels('It is recorded in Sahih al-Bukhari, Book of Faith.', RIQAQ) == ['FAIL']
    assert levels('Приводится в Сахихе аль-Бухари, в разделе о единобожии.', RIQAQ) == ['FAIL']


def test_the_right_book_passes_in_four_languages():
    for line in ('Sahih al-Bukhari, the Book of Ar-Riqaq.',
                 'в книге о смягчении сердец',
                 'Бухорийнинг Риқоқ китобида',
                 'дар китоби риқоқи Саҳеҳи Бухорӣ'):
        assert levels(line, RIQAQ) == [], line


def test_an_empty_column_warns_and_a_number_alone_is_silent():
    assert levels('Sahih al-Bukhari, Book of Faith.') == ['WARN']
    assert levels('Sahih al-Bukhari 6491, narrated by Ibn Abbas.') == []

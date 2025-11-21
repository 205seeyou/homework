import pytest

import library


def test_borrow_success_reduces_stock():
    lib = library.Library()
    lib.add_user('alice')
    lib.add_book('1984', count=3)

    assert lib.get_stock('1984') == 3
    assert lib.borrow_book('alice', '1984') is True
    assert lib.get_stock('1984') == 2


def test_user_not_found_raises():
    lib = library.Library()
    lib.add_book('Hamlet', count=1)

    with pytest.raises(library.UserNotFoundError):
        lib.borrow_book('unknown_user', 'Hamlet')


def test_book_not_found_raises():
    lib = library.Library()
    lib.add_user('bob')

    with pytest.raises(library.BookNotFoundError):
        lib.borrow_book('bob', 'nonexistent')


def test_out_of_stock_raises():
    lib = library.Library()
    lib.add_user('carol')
    lib.add_book('Clean Code', count=0)

    with pytest.raises(library.OutOfStockError):
        lib.borrow_book('carol', 'Clean Code')


def test_multiple_borrows_until_depleted():
    lib = library.Library()
    lib.add_user('dave')
    lib.add_book('The Hobbit', count=2)

    assert lib.borrow_book('dave', 'The Hobbit') is True
    assert lib.get_stock('The Hobbit') == 1
    # second borrow succeeds
    assert lib.borrow_book('dave', 'The Hobbit') is True
    assert lib.get_stock('The Hobbit') == 0

    # now it should be out of stock
    with pytest.raises(library.OutOfStockError):
        lib.borrow_book('dave', 'The Hobbit')

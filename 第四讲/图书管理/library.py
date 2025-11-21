class UserNotFoundError(Exception):
    pass


class BookNotFoundError(Exception):
    pass


class OutOfStockError(Exception):
    pass


class Library:
    """简单的内存图书库实现，用于单元测试演示。"""

    def __init__(self):
        # 用户集合（存用户名或用户 id）
        self.users = set()
        # 书名 -> 库存
        self.books = {}

    def add_user(self, user):
        self.users.add(user)

    def add_book(self, book, count=1):
        if count < 0:
            raise ValueError("count must be >= 0")
        self.books[book] = self.books.get(book, 0) + count

    def get_stock(self, book):
        return self.books.get(book, 0)

    def borrow_book(self, user, book):
        """借书函数：检查用户存在、书存在且有库存，借书后库存 -1 并返回 True。

        抛出：UserNotFoundError, BookNotFoundError, OutOfStockError
        """
        if user not in self.users:
            raise UserNotFoundError(f"User not found: {user}")

        if book not in self.books:
            raise BookNotFoundError(f"Book not found: {book}")

        if self.books[book] <= 0:
            raise OutOfStockError(f"Out of stock: {book}")

        self.books[book] -= 1
        return True


# 方便性的模块级函数：若不传入 library 实例则使用临时实例（测试时建议传入 Library 实例）
_DEFAULT_LIB = Library()


def borrow_book(user, book, library=None):
    """模块级包装函数，兼容题目要求的函数签名 borrow_book(user, book)。

    推荐在测试/生产中显式创建并传入 `Library()` 实例以保证隔离性。
    """
    lib = library if library is not None else _DEFAULT_LIB
    return lib.borrow_book(user, book)

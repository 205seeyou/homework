# test_palindrome.py

import pytest
from palindrome import is_palindrome, get_palindrome_info

def test_empty_string():
    """测试空字符串"""
    assert is_palindrome("") == True
    assert get_palindrome_info("")['is_palindrome'] == True

def test_single_character():
    """测试单个字符"""
    assert is_palindrome("a") == True
    assert is_palindrome("5") == True
    assert is_palindrome("Z") == True

def test_basic_palindromes():
    """测试基本回文"""
    assert is_palindrome("madam") == True
    assert is_palindrome("racecar") == True
    assert is_palindrome("level") == True
    assert is_palindrome("radar") == True

def test_non_palindromes():
    """测试非回文"""
    assert is_palindrome("hello") == False
    assert is_palindrome("world") == False
    assert is_palindrome("python") == False

def test_case_insensitive():
    """测试大小写不敏感"""
    assert is_palindrome("Madam") == True
    assert is_palindrome("RaceCar") == True
    assert is_palindrome("LeVel") == True

def test_ignore_non_alphanumeric():
    """测试忽略非字母数字字符"""
    assert is_palindrome("A man, a plan, a canal: Panama") == True
    assert is_palindrome("Was it a car or a cat I saw?") == True
    assert is_palindrome("No 'x' in Nixon") == True

def test_numbers_and_symbols():
    """测试数字和符号"""
    assert is_palindrome("12321") == True
    assert is_palindrome("12345") == False
    assert is_palindrome("1a2b3c3b2a1") == True
    assert is_palindrome("!@#$%^&*()") == True  # 空清理后

def test_long_palindrome():
    """测试长回文"""
    long_palindrome = "a" * 1000
    assert is_palindrome(long_palindrome) == True
    
    almost_palindrome = "a" * 1000 + "b"
    assert is_palindrome(almost_palindrome) == False

def test_get_palindrome_info():
    """测试获取回文信息函数"""
    info = get_palindrome_info("A man, a plan, a canal: Panama")
    
    assert info['original_string'] == "A man, a plan, a canal: Panama"
    assert info['cleaned_string'] == "amanaplanacanalpanama"
    assert info['is_palindrome'] == True
    assert info['length'] == 30
    assert info['cleaned_length'] == 21

@pytest.mark.parametrize("test_input, expected", [
    ("", True),
    ("a", True),
    ("ab", False),
    ("aa", True),
    ("abba", True),
    ("abcba", True),
    ("abcde", False),
    ("A", True),
    ("AbBa", True),
    ("12321", True),
    ("12345", False),
])
def test_parametrized_cases(test_input, expected):
    """参数化测试"""
    assert is_palindrome(test_input) == expected

if __name__ == "__main__":
    pytest.main(["-v", __file__])
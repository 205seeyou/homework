"""
密码验证函数测试用例
函数：isValidPassword(s: str) -> bool
要求：长度6-12位，必须包含数字和字母
"""

import re
import pytest

def isValidPassword(s: str) -> bool:
    """验证密码是否有效"""
    if not isinstance(s, str):
        return False
    
    # 检查密码长度（6-12位）
    if len(s) < 6 or len(s) > 12:
        return False
    
    # 检查是否包含至少一个字母和一个数字
    has_letter = bool(re.search(r'[a-zA-Z]', s))
    has_number = bool(re.search(r'[0-9]', s))
    
    return has_letter and has_number

# 测试用例
def test_valid_passwords():
    """测试有效密码（等价类划分）"""
    valid_passwords = [
        "Abc123",      # 长度6位，包含字母和数字
        "Password123", # 长度10位，包含字母和数字
        "a1B2c3d4",    # 长度8位，包含大小写字母和数字
        "xYz789",      # 长度6位，小写字母开头
        "123Abc789"    # 长度9位，数字开头
    ]
    for password in valid_passwords:
        assert isValidPassword(password) == True, f"密码 '{password}' 应该有效"

def test_invalid_passwords_too_short():
    """测试无效密码：长度太短（等价类划分）"""
    invalid_passwords = [
        "A123",        # 长度4位
        "abc1",        # 长度4位
        "12345",       # 长度5位
        "a"            # 长度1位
    ]
    for password in invalid_passwords:
        assert isValidPassword(password) == False, f"密码 '{password}' 应该无效（太短）"

def test_invalid_passwords_too_long():
    """测试无效密码：长度太长（等价类划分）"""
    invalid_passwords = [
        "Password123456",  # 长度14位
        "a1b2c3d4e5f6g7",  # 长度15位
        "1234567890123"    # 长度13位
    ]
    for password in invalid_passwords:
        assert isValidPassword(password) == False, f"密码 '{password}' 应该无效（太长）"

def test_invalid_passwords_only_letters():
    """测试无效密码：仅含字母（等价类划分）"""
    invalid_passwords = [
        "abcdef",          # 长度6位，仅字母
        "ABCDEFGHIJKL",    # 长度12位，仅字母
        "Password"         # 长度8位，仅字母
    ]
    for password in invalid_passwords:
        assert isValidPassword(password) == False, f"密码 '{password}' 应该无效（仅含字母）"

def test_invalid_passwords_only_numbers():
    """测试无效密码：仅含数字（等价类划分）"""
    invalid_passwords = [
        "123456",          # 长度6位，仅数字
        "012345678901",    # 长度12位，仅数字
        "111111"           # 长度6位，仅数字
    ]
    for password in invalid_passwords:
        assert isValidPassword(password) == False, f"密码 '{password}' 应该无效（仅含数字）"

def test_invalid_passwords_special_characters():
    """测试无效密码：特殊情况（等价类划分）"""
    invalid_passwords = [
        "!@#$%^",          # 仅含特殊字符
        "Abc def",         # 包含空格
        " 123456a",        # 开头有空格
        "abc123 "          # 结尾有空格
    ]
    for password in invalid_passwords:
        assert isValidPassword(password) == False, f"密码 '{password}' 应该无效（特殊字符）"

def test_password_boundary_values():
    """测试边界值（边界值分析法）"""
    # 边界值测试
    assert isValidPassword("A1234") == False, "5位密码应该无效"
    assert isValidPassword("A12345") == True, "6位密码应该有效"
    assert isValidPassword("A12345678901") == True, "12位密码应该有效"
    assert isValidPassword("A123456789012") == False, "13位密码应该无效"

def test_password_edge_cases():
    """测试边缘情况"""
    # 空值测试
    assert isValidPassword("") == False, "空密码应该无效"
    assert isValidPassword(None) == False, "None应该无效"
    
    # 混合大小写和数字
    assert isValidPassword("a1B") == False, "太短但包含字母和数字应该无效"
    assert isValidPassword("a1BcDeFgHiJkLm") == False, "太长但包含字母和数字应该无效"

if __name__ == "__main__":
    # 运行所有测试
    pytest.main([__file__, "-v"])
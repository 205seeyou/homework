# palindrome.py

def is_palindrome(s: str) -> bool:
    """
    判断一个字符串是否为回文
    
    回文是指正读和反读都一样的字符串。
    忽略大小写和非字母数字字符。
    
    Args:
        s: 要判断的字符串
        
    Returns:
        如果是回文返回True，否则返回False
    """
    # 清理字符串：只保留字母数字字符，并转换为小写
    cleaned = ''.join(char.lower() for char in s if char.isalnum())
    
    # 如果清理后的字符串为空，返回True
    if not cleaned:
        return True
    
    # 判断是否为回文
    left, right = 0, len(cleaned) - 1
    while left < right:
        if cleaned[left] != cleaned[right]:
            return False
        left += 1
        right -= 1
    
    return True

def get_palindrome_info(s: str) -> dict:
    """
    获取字符串的回文信息
    
    Args:
        s: 要分析的字符串
        
    Returns:
        包含回文判断结果和相关信息的字典
    """
    result = is_palindrome(s)
    cleaned = ''.join(char.lower() for char in s if char.isalnum())
    
    return {
        'original_string': s,
        'cleaned_string': cleaned,
        'is_palindrome': result,
        'length': len(s),
        'cleaned_length': len(cleaned)
    }
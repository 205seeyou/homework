# app.py - 被测试的Flask应用

from flask import Flask, render_template_string, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = 'test_secret_key'

# 模拟用户数据库
users = {
    'admin': 'admin123',
    'user1': 'password1',
    'user2': 'password2'
}

@app.route('/')
def index():
    """首页"""
    if 'username' in session:
        return f"""
        <html>
            <head><title>首页</title></head>
            <body>
                <h1>欢迎, {session['username']}!</h1>
                <p><a href="/logout">退出登录</a></p>
            </body>
        </html>
        """
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    """登录页面"""
    error = ''
    if request.method == 'POST':
        username = request.form.get('username', '')
        password = request.form.get('password', '')
        
        if username in users and users[username] == password:
            session['username'] = username
            return redirect(url_for('index'))
        else:
            error = '用户名或密码错误'
    
    return f"""
    <html>
        <head><title>用户登录</title></head>
        <body>
            <h1>用户登录</h1>
            <form method="post" action="/login">
                <div>
                    <label>用户名:</label>
                    <input type="text" name="username" required>
                </div>
                <div>
                    <label>密码:</label>
                    <input type="password" name="password" required>
                </div>
                <div>
                    <button type="submit">登录</button>
                </div>
                {% if error %}
                <div style="color: red;">{error}</div>
                {% endif %}
            </form>
        </body>
    </html>
    """

@app.route('/logout')
def logout():
    """退出登录"""
    session.pop('username', None)
    return redirect(url_for('login'))

if __name__ == '__main__':
    app.run(debug=True, port=5000)
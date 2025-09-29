from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Halaman awal langsung ke login
@app.route('/')
def home():
    return redirect(url_for('login'))

# Login Page
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        # Cek login sederhana
        if username == 'Mufarz' and password == 'Family':
            return redirect(url_for('index'))
        else:
            return render_template('login.html', error="Username atau password salah!")

    return render_template('login.html')

# Index (setelah login)
@app.route('/index')
def index():
    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True)
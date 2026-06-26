from flask import Flask, render_template

app = Flask(__name__)

# الصفحة الأولى
@app.route('/')
def home():
    return render_template('home.html')

# صفحة المستويات
@app.route('/levels')
def levels():
    return render_template('levels.html')

# صفحة المواد
@app.route('/subjects')
def subjects():
    return render_template('subjects.html')

# صفحة المحاور
@app.route('/chapters')
def chapters():
    return render_template('chapters.html')

if __name__ == '__main__':
    app.run(debug=True)
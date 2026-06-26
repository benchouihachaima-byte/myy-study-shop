from flask import Flask, render_template

app = Flask(__name__)

# قائمة الملخصات
my_summaries = [
    {"name": "ملخص الفيزياء: النووي", "price": "500 دج"},
    {"name": "ملخص الرياضيات: الدوال", "price": "600 دج"},
    {"name": "ملخص العلوم: المناعة", "price": "450 دج"}
]

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/products')
def products():
    return render_template('index.html', summaries=my_summaries)

if __name__ == '__main__':
    app.run(debug=True)
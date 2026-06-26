from flask import Flask, render_template

app = Flask(__name__)

# قاعدة البيانات منظمة: المستوى -> المادة -> قائمة الملخصات
data = {
    "السنة الأولى": {
        "الرياضيات": ["دوال 1", "هندسة 1"],
        "الفيزياء": ["قياسات فيزيائية"]
    },
    "السنة الثانية": {
        "الرياضيات": ["دوال 2", "متتاليات"],
        "العلوم": ["المناعة"]
    },
    "السنة الثالثة": {
        "الرياضيات": ["دوال أسية"],
        "الفيزياء": ["النووي"]
    }
}

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/levels')
def levels():
    return render_template('levels.html')

@app.route('/subjects/<level>')
def subjects(level):
    return render_template('subjects.html', level=level, subjects=data.get(level, {}))

if __name__ == '__main__':
    app.run(debug=True)
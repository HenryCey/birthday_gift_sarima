from flask import Flask, render_template

app = Flask(__name__)


@app.route('/')
def index():
    return render_template('index.html')

@app.route('/home')
def home():
    return render_template('home.html')

@app.route('/medical')
def medical():
    return render_template('medical.html')

@app.route('/makeup')
def makeup():
    return render_template('makeup.html')


@app.route('/poem')
def poem():
    return render_template('poem.html')

@app.route('/video')
def video():
    return render_template('video.html')

@app.route('/gallery')
def gallery():
    return render_template('gallery.html')

@app.route('/wishes')
def wishes():
    return render_template('wishes.html')

@app.route('/memory')
def memory():
    return render_template('memory.html')

@app.route('/future')
def future():
    return render_template('future.html')

@app.route('/birthday_card')
def birthday_card():
    return render_template('birthday_card.html')

@app.route('/final')
def final():
    return render_template('final.html')



if __name__ == '__main__':
    app.run(debug=True)

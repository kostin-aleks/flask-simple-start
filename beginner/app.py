"""
Main application
"""

from flask import Flask
from flask import render_template

app = Flask(__name__)


@app.route('/')
def hello_world():
    return 'Hello, World!'


@app.route('/hello/<name>')
def hello(name):
    return render_template('hello.html', name=name)


@app.route('/about')
def about():
    return 'This is the about page'


if __name__ == '__main__':
    app.run(debug=True)

from flask import Flask, render_template


app = Flask(__name__)

@app.route("/")
def hello_world():
    return render_template('index.html')

@app.route("/catalog_Ferrari")
def catalog_Ferrari():
    return render_template('catalog_Ferrari.html')

@app.route("/catalog_Formula1")
def catalog_Formula1():
    return render_template('catalog_Formula1.html')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)

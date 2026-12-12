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

# --- машины Ferrari ---


@app.route('/Ferrari_1')
def Ferrari_1():
    return render_template('Cards_Ferrari/Ferrari_1.html')

@app.route('/Ferrari_2')
def Ferrari_2():
    return render_template('Cards_Ferrari/Ferrari_2.html')

@app.route('/Ferrari_3')
def Ferrari_3():
    return render_template('Cards_Ferrari/Ferrari_3.html')

@app.route('/Ferrari_4')
def Ferrari_4():
    return render_template('Cards_Ferrari/Ferrari_4.html')

@app.route('/Ferrari_5')
def Ferrari_5():
    return render_template('Cards_Ferrari/Ferrari_5.html')

@app.route('/Ferrari_6')
def Ferrari_6():
    return render_template('Cards_Ferrari/Ferrari_6.html')

@app.route('/Ferrari_7')
def Ferrari_7():
    return render_template('Cards_Ferrari/Ferrari_7.html')

@app.route('/Ferrari_8')
def Ferrari_8():
    return render_template('Cards_Ferrari/Ferrari_8.html')

@app.route('/Ferrari_9')
def Ferrari_9():
    return render_template('Cards_Ferrari/Ferrari_9.html')

@app.route('/Ferrari_10')
def Ferrari_10():
    return render_template('Cards_Ferrari/Ferrari_10.html')

@app.route('/Ferrari_11')
def Ferrari_11():
    return render_template('Cards_Ferrari/Ferrari_11.html')

@app.route('/Ferrari_12')
def Ferrari_12():
    return render_template('Cards_Ferrari/Ferrari_12.html')

@app.route('/Ferrari_13')
def Ferrari_13():
    return render_template('Cards_Ferrari/Ferrari_13.html')

@app.route('/Ferrari_14')
def Ferrari_14():
    return render_template('Cards_Ferrari/Ferrari_14.html')

@app.route('/Ferrari_15')
def Ferrari_15():
    return render_template('Cards_Ferrari/Ferrari_15.html')

@app.route('/Ferrari_16')
def Ferrari_16():
    return render_template('Cards_Ferrari/Ferrari_16.html')

@app.route('/Ferrari_17')
def Ferrari_17():
    return render_template('Cards_Ferrari/Ferrari_17.html')

@app.route('/Ferrari_18')
def Ferrari_18():
    return render_template('Cards_Ferrari/Ferrari_18.html')

@app.route('/Ferrari_19')
def Ferrari_19():
    return render_template('Cards_Ferrari/Ferrari_19.html')

@app.route('/Ferrari_20')
def Ferrari_20():
    return render_template('Cards_Ferrari/Ferrari_20.html')

# --- болидовы Формулы-1 ---


@app.route('/Formula_1')
def Formula_1():
    return render_template('Cards_Formula/Formula_1.html')

@app.route('/Formula_2')
def Formula_2():
    return render_template('Cards_Formula/Formula_2.html')

@app.route('/Formula_3')
def Formula_3():
    return render_template('Cards_Formula/Formula_3.html')

@app.route('/Formula_4')
def Formula_4():
    return render_template('Cards_Formula/Formula_4.html')

@app.route('/Formula_5')
def Formula_5():
    return render_template('Cards_Formula/Formula_5.html')

@app.route('/Formula_6')
def Formula_6():
    return render_template('Cards_Formula/Formula_6.html')

@app.route('/Formula_7')
def Formula_7():
    return render_template('Cards_Formula/Formula_7.html')

@app.route('/Formula_8')
def Formula_8():
    return render_template('Cards_Formula/Formula_8.html')

@app.route('/Formula_9')
def Formula_9():
    return render_template('Cards_Formula/Formula_9.html')

@app.route('/Formula_10')
def Formula_10():
    return render_template('Cards_Formula/Formula_10.html')

@app.route('/Formula_11')
def Formula_11():
    return render_template('Cards_Formula/Formula_11.html')

@app.route('/Formula_12')
def Formula_12():
    return render_template('Cards_Formula/Formula_12.html')

@app.route('/Formula_13')
def Formula_13():
    return render_template('Cards_Formula/Formula_13.html')

@app.route('/Formula_14')
def Formula_14():
    return render_template('Cards_Formula/Formula_14.html')

@app.route('/Formula_15')
def Formula_15():
    return render_template('Cards_Formula/Formula_15.html')

@app.route('/Formula_16')
def Formula_16():
    return render_template('Cards_Formula/Formula_16.html')

@app.route('/Formula_17')
def Formula_17():
    return render_template('Cards_Formula/Formula_17.html')

@app.route('/Formula_18')
def Formula_18():
    return render_template('Cards_Formula/Formula_18.html')

@app.route('/Formula_19')
def Formula_19():
    return render_template('Cards_Formula/Formula_19.html')

@app.route('/Formula_20')
def Formula_20():
    return render_template('Cards_Formula/Formula_20.html')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)

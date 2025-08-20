from flask import Flask, render_template, request
import pickle
import pandas as pd

# Initialize Flask app
app = Flask(__name__)

# Load the trained machine learning model (crop prediction model)
model = pickle.load(open('crop_prediction_model.pkl', 'rb'))

@app.route('/')
def home():
    return render_template('index.html')
@app.route('/wheat')
def wheat():
    return render_template('featured_crops/wheat.html')
@app.route('/rice')
def rice():
    return render_template('featured_crops/rice.html')
@app.route('/maize')
def maize():
    return render_template('featured_crops/maize.html')
@app.route('/sugarcane')
def sugarcane():
    return render_template('featured_crops/sugarcane.html')
@app.route('/potato')
def potato():
    return render_template('featured_crops/potato.html')
@app.route('/tomato')
def tomato():
    return render_template('featured_crops/tomato.html')
@app.route('/cotton')
def cotton():
    return render_template('featured_crops/cotton.html')
@app.route('/barley')
def barley():
    return render_template('featured_crops/barley.html')
@app.route('/soybean')
def soybean():
    return render_template('featured_crops/soybean.html')
@app.route('/onion')
def onion():
    return render_template('featured_crops/onion.html')
@app.route('/pea')
def pea():
    return render_template('featured_crops/pea.html')
@app.route('/banana')
def banana():
    return render_template('featured_crops/banana.html')
@app.route('/apple')
def apple():
    return render_template('featured_crops/apple.html')
@app.route('/mango')
def mango():
    return render_template('featured_crops/mango.html')
@app.route('/cabbage')
def cabbage():
    return render_template('featured_crops/cabbage.html')
@app.route('/carrot')
def carrot():
    return render_template('featured_crops/carrot.html')
@app.route('/garlic')
def garlic():
    return render_template('featured_crops/garlic.html')
@app.route('/ginger')
def ginger():
    return render_template('featured_crops/ginger.html')
@app.route('/grapes')
def grapes():
    return render_template('featured_crops/grapes.html')
@app.route('/orange')
def orange():
    return render_template('featured_crops/orange.html')
@app.route('/predict')
def predict_form():
    return render_template('predict.html')

@app.route('/predict', methods=['POST'])
def predict():
    # Extract form data
    N = float(request.form['N'])
    P = float(request.form['P'])
    K = float(request.form['K'])
    temperature = float(request.form['temperature'])
    humidity = float(request.form['humidity'])
    ph = float(request.form['ph'])
    rainfall = float(request.form['rainfall'])

    # Prepare input data for prediction (you may need to preprocess this depending on the model)
    input_data = pd.DataFrame({
        'N': [N],
        'P': [P],
        'K': [K],
        'temperature': [temperature],
        'humidity': [humidity],
        'ph': [ph],
        'rainfall': [rainfall]
    })

    # Get the prediction from the model
    predicted_crop = model.predict(input_data)

    # Return result page with the predicted crop
    return render_template('result.html', crop=predicted_crop[0])

if __name__ == '__main__':
    app.run(debug=True)
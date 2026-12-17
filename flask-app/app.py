from flask import Flask, render_template, request
import mlflow
from preprocessing_utility import normalize_text
import pickle

app = Flask(__name__)

# load model from model registry

# fetch the latest model version dynamically
# def get_latest_model_version(model_name):
#     client = MlflowClient()
#     latest_version = client.get_latest_version(model_name, stages = ["Production"])
#     if not latest_version:
#         latest_version = client.get_latest_version(model_name, stages = ["None"])
#     return latest_version[0].version if latest_version else None


# Set AWS tracking URI
mlflow.set_tracking_uri("http://3.26.48.7:5000")

# Model details
model_name = "my_model"
model_version = 3

model_uri = f"models:/{model_name}/{model_version}"

# Load the model
model = mlflow.pyfunc.load_model(model_uri)


# load vectorizer
vectorizer = pickle.load(open('models/vectorizer.pkl', 'rb'))


@app.route('/')
def home():
    return render_template("index.htm", result = None)


@app.route('/predict', methods = ['POST'])
def predict():
    text = request.form['text']


    # clean
    text = normalize_text(text)

    # bow
    features = vectorizer.transform([text])

    # prediction
    result = model.predict(features)

    # show
    return render_template('index.htm', result = result[0])

if __name__ == '__main__':
    app.run(debug = True)

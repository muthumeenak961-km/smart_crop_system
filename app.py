import os
os.environ["JAVA_HOME"] = "/usr/lib/jvm/java-11-openjdk-amd64"

from flask import Flask, render_template, request, jsonify
from pyspark.sql import SparkSession
from pyspark.ml import PipelineModel

app = Flask(__name__)

# Start Spark (local mode)
spark = SparkSession.builder \
    .appName("Crop Prediction Dashboard") \
    .master("local[*]") \
    .getOrCreate()

# Load trained model
model = PipelineModel.load("model")

# Home route
@app.route('/')
def home():
    return render_template('index.html')

# Prediction API (REAL-TIME)
@app.route('/predict', methods=['POST'])
def predict():
    try:
        # Get inputs from frontend
        temp = float(request.form['Temperature'])
        humidity = float(request.form['Humidity'])
        rainfall = float(request.form['Rainfall'])
        ph = float(request.form['Soil_pH'])
        nitrogen = float(request.form['Nitrogen'])
        phosphorus = float(request.form['Phosphorus'])
        potassium = float(request.form['Potassium'])
        soil = request.form['Soil_Type']

        # Create Spark DataFrame
        data = spark.createDataFrame([(
            temp, humidity, rainfall, ph,
            nitrogen, phosphorus, potassium, soil
        )], [
            "Temperature", "Humidity", "Rainfall",
            "Soil_pH", "Nitrogen", "Phosphorus",
            "Potassium", "Soil_Type"
        ])

        # Prediction
        result = model.transform(data)
        pred = result.select("prediction").collect()[0][0]

        # Convert index → crop name
        labels = model.stages[1].labels
        crop = labels[int(pred)]

        # Return JSON response
        return jsonify({
            "crop": crop,
            "values": [temp, humidity, rainfall, nitrogen, phosphorus, potassium]
        })

    except Exception as e:
        return jsonify({"error": str(e)})

# Run app
if __name__ == "__main__":
    app.run(debug=True)
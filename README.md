# Smart Crop Recommendation System

## Overview
The Smart Crop Recommendation System is a Machine Learning-based application developed using Python, PySpark, Hadoop, and Flask. The system recommends suitable crops based on soil and environmental parameters such as temperature, humidity, rainfall, soil type, pH, nitrogen, phosphorus, and potassium levels.

## Features
- Crop prediction using Machine Learning
- Data processing with PySpark
- Hadoop-based big data environment
- User-friendly web interface using Flask
- Soil and climate parameter analysis
- Automated model training and prediction

## Technologies Used
- Python
- Flask
- PySpark
- Hadoop
- Machine Learning
- HTML/CSS

## Project Structure

smart_crop_system/
│
├── app.py
├── generate_data.py
├── train_model.py
├── crop_data.csv
├── templates/
│   └── index.html
└── model/


## How to Run

### Generate Dataset
bash
python3 generate_data.py


### Train the Model
bash
python3 train_model.py


### Run the Application
bash
python3 app.py


## Input Parameters
- Temperature
- Humidity
- Rainfall
- Soil Type
- Soil pH
- Nitrogen
- Phosphorus
- Potassium

## Output
The system predicts the most suitable crop for the given soil and environmental conditions.

## Future Enhancements
- Real-time weather integration
- Advanced crop recommendation algorithms
- Mobile application support
- Fertilizer recommendation system

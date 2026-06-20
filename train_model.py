import os
os.environ["JAVA_HOME"] = "/usr/lib/jvm/java-11-openjdk-amd64"
from pyspark.sql import SparkSession
from pyspark.ml.feature import StringIndexer, VectorAssembler
from pyspark.ml.classification import DecisionTreeClassifier
from pyspark.ml import Pipeline

spark = SparkSession.builder \
    .appName("Crop Model") \
    .master("local[*]") \
    .getOrCreate()

data = spark.read.csv("crop_data.csv", header=True, inferSchema=True)

soil_indexer = StringIndexer(inputCol="Soil_Type", outputCol="Soil_Index")
crop_indexer = StringIndexer(inputCol="Crop", outputCol="label")

assembler = VectorAssembler(
    inputCols=[
        "Temperature","Humidity","Rainfall",
        "Soil_pH","Nitrogen","Phosphorus","Potassium",
        "Soil_Index"
    ],
    outputCol="features"
)

dt = DecisionTreeClassifier(labelCol="label", featuresCol="features")

pipeline = Pipeline(stages=[soil_indexer, crop_indexer, assembler, dt])

model = pipeline.fit(data)
model.write().overwrite().save("model")

print("✅ Model trained")

spark.stop()
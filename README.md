# CropAdvisor
A web application that recommends the suitable crop for cultivation based on prevailing conditions.
## Data
The columns of the dataset are: 
1. **N** - ratio of Nitrogen content in soil
2. **P** - ratio of Phosphorous content in soil
3. **K** - ratio of Potassium content in soil
4. **temperature** - temperature in degree Celsius
5. **humidity** - relative humidity in %
6. **ph** - ph value of soil
7. **rainfall** - rainfall in mm
## Preprocessing
1. Checking for duplicate rows. No duplicate rows have been identified in the dataset.
2. Checking for missing values. No missing values have been identified in the dataset.
3. Checking for outliers. Outliers have been identified in all columns except column N. The outliers are not removed since the conditions required by different crops are different.
4. Checking for skewness. Skewness have been identified in multiple columns and corresponding transformations are applied to these columns.
5. Label encoding is applied to the target column.
## Model Training
An Artificial Neural Network is trained on the dataset.
## Saving
The trained model, encoder and scaler was saved.
## User Interface
User interface for this application was created using Streamlit.
## Docker Deployment
The project is containerized using a root Dockerfile.
## Build the image
```bash
docker build -t cropadvisor .
```
### Run the container
```bash
docker run -d --name cropadvisor -p 8501:8501 cropadvisor
```
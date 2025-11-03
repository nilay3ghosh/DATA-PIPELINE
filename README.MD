# 🏠 Real Estate Data Pipeline - ETL Project

## 📋 Overview

This ETL (Extract, Transform, Load) pipeline automates the preprocessing of real estate sales data for machine learning applications. The pipeline handles data cleaning, feature scaling, encoding, and train-test splitting to prepare data for predictive modeling.

## 🎯 Features

- **Automated Data Extraction**: Loads raw CSV data from specified directory
- **Intelligent Preprocessing**: 
  - Handles missing values (mean imputation for numeric, mode for categorical)
  - Standardizes numeric features using StandardScaler
  - One-hot encodes categorical variables
- **Train-Test Split**: Automatically splits data into 80% training and 20% testing sets
- **Modular Design**: Built with scikit-learn pipelines for reproducibility
- **Output Management**: Saves processed data in organized directory structure

## 📊 Dataset Information

The pipeline processes a real estate dataset with **31 features** including:

### Numeric Features (31 total)
- `Sale_Price` - Target variable (if applicable)
- `No of Bedrooms` - Number of bedrooms
- `No of Bathrooms` - Number of bathrooms
- `Flat Area (in Sqft)` - Interior square footage
- `Lot Area (in Sqft)` - Land area
- `No of Floors` - Number of floors
- `Overall Grade` - Property grade rating
- `Age of House (in Years)` - Property age
- `Latitude` & `Longitude` - Geographic coordinates
- **Condition indicators**: Excellent, Fair, Good, Okay
- **Renovation indicators**: Ever_Renovated_Yes, Years Since Renovation
- **Location groups**: Zipcode_Group_1 through Zipcode_Group_9
- And more...

### Categorical Features
Currently, all features are numeric (including one-hot encoded categorical variables from preprocessing)

## 🛠️ Installation

### Prerequisites
- Python 3.7 or higher
- pip package manager

### Setup Steps

1. **Clone or download the project**
   ```bash
   cd MACHINE_LEARNING___PYTHON/DATAPIPELINE_DEVELOPMENT
   ```

2. **Install required packages**
   ```bash
   pip install -r requirements.txt
   ```

3. **Verify directory structure**
   ```
   DATAPIPELINE_DEVELOPMENT/
   ├── data/
   │   ├── raw/
   │   │   └── input_data.csv
   │   └── processed/
   ├── data_pipeline.py
   ├── requirements.txt
   └── README.md
   ```

## 🚀 Usage

### Basic Execution

Run the pipeline from your IDE (Spyder, PyCharm, etc.) or command line:

```python
# In IDE (Spyder)
runfile('D:/MACHINE_LEARNING___PYTHON/DATAPIPELINE_DEVELOPMENT/data_pipeline.py', 
        wdir='D:/MACHINE_LEARNING___PYTHON/DATAPIPELINE_DEVELOPMENT')
```

```bash
# In command line
python data_pipeline.py
```

### Expected Output

```
📥 Loading raw data...
Raw Data Snapshot:
   Sale_Price  ...  Zipcode_Group_Zipcode_Group_9
0    221900.0  ...                              0
1    538000.0  ...                              0
...

⚙️ Running transformations...
✅ ETL process completed successfully!
Processed data saved in: data/processed
```

### Output Files

The pipeline generates the following files in `data/processed/`:

- `X_train.csv` - Processed training features
- `X_test.csv` - Processed testing features
- `y_train.csv` - Training labels (if target column exists)
- `y_test.csv` - Testing labels (if target column exists)

## 🔧 Configuration

### Modify Input Path
Edit the `RAW_DATA_PATH` variable in `data_pipeline.py`:

```python
RAW_DATA_PATH = "your/custom/path/to/data.csv"
```

### Adjust Train-Test Split
Modify the `test_size` parameter (default: 0.2 = 20% test data):

```python
train_test_split(X, y, test_size=0.3, random_state=42)  # 30% test data
```

### Change Preprocessing Strategy

**For numeric features:**
```python
numeric_transformer = Pipeline(steps=[
    ("imputer", SimpleImputer(strategy="median")),  # Use median instead of mean
    ("scaler", StandardScaler())
])
```

**For categorical features:**
```python
categorical_transformer = Pipeline(steps=[
    ("imputer", SimpleImputer(strategy="constant", fill_value="missing")),
    ("encoder", OneHotEncoder(handle_unknown="ignore"))
])
```

## 📁 Project Structure

```
DATAPIPELINE_DEVELOPMENT/
│
├── data/
│   ├── raw/
│   │   └── input_data.csv          # Raw input data (31 columns)
│   └── processed/
│       ├── X_train.csv             # Processed training features
│       ├── X_test.csv              # Processed testing features
│       ├── y_train.csv             # Training labels
│       └── y_test.csv              # Testing labels
│
├── data_pipeline.py                # Main ETL pipeline script
├── requirements.txt                # Python dependencies
└── README.md                       # Project documentation
```

## 🧪 Pipeline Architecture

```
Raw Data (CSV)
    ↓
Extract (pd.read_csv)
    ↓
Transform
├── Numeric Features → Impute (mean) → Scale (StandardScaler)
└── Categorical Features → Impute (mode) → OneHotEncode
    ↓
Train-Test Split (80/20)
    ↓
Load (Save to CSV)
```

## 🔍 Troubleshooting

### Common Issues

**1. File Not Found Error**
```
FileNotFoundError: [Errno 2] No such file or directory
```
**Solution**: Verify `RAW_DATA_PATH` points to correct location

**2. Missing Target Column**
The pipeline automatically detects if 'target' column exists. If missing, it processes all columns as features.

**3. Memory Issues with Large Datasets**
Consider using chunking:
```python
df = pd.read_csv(RAW_DATA_PATH, chunksize=10000)
```

## 📈 Next Steps

After running this pipeline, you can:

1. **Train ML Models**: Use the processed data for regression/classification
   ```python
   from sklearn.linear_model import LinearRegression
   model = LinearRegression()
   model.fit(X_train_processed, y_train)
   ```

2. **Feature Engineering**: Add domain-specific features
3. **Model Evaluation**: Compare multiple algorithms
4. **Deployment**: Export models using joblib/pickle

## 🤝 Contributing

Suggestions for improvement:
- Add data quality checks
- Implement logging
- Add feature selection
- Create visualization module
- Add unit tests

## 📝 License

This project is for educational and development purposes.

## 👤 Author

NILAY GHOSH 
Created: November 3, 2025

## 📧 Support

For issues or questions, please review the troubleshooting section or check scikit-learn documentation.

---


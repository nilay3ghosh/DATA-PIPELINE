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

Below are 60 interview questions with answers based on your Real Estate Data Pipeline – ETL Project. They are written in a copy-friendly format so you can paste them into Word, Google Docs, or your interview preparation notes.

The questions progress from basic project explanations to technical and scenario-based questions. The answers are based on your README; where the README does not specify implementation details, I have marked what you should verify in your actual Python code.

# Real Estate Data Pipeline – 60 Interview Questions and Answers

## Section 1: Project Introduction and Overview

Q1. Explain your Real Estate Data Pipeline project.

Answer:\
My Real Estate Data Pipeline is an ETL-based data preprocessing project developed using Python and Scikit-learn. It automates the process of extracting raw real estate data from CSV files, cleaning missing values, scaling numerical features, encoding categorical variables, splitting the dataset into training and testing sets, and saving the processed data for machine learning applications.

Q2. What is the main objective of this project?

Answer:\
The main objective is to automate data preprocessing and make raw real estate data suitable for machine learning models. It reduces repetitive manual work and ensures a consistent preprocessing workflow.

Q3. What does ETL stand for?

Answer:\
ETL stands for:

- Extract – Collect data from a source.
- Transform – Clean and modify data into a usable format.
- Load – Save the processed data to a destination.

Q4. Why did you choose real estate data for this project?

Answer:\
Real estate datasets contain different types of property-related information, such as sale price, bedrooms, bathrooms, property area, location, condition, and renovation history. These features make the dataset suitable for demonstrating data preprocessing techniques used in property price prediction.

Q5. Which technologies did you use?

Answer:

- Python – Main programming language.
- Pandas – Data loading and manipulation.
- NumPy – Numerical operations.
- Scikit-learn – Preprocessing and machine learning utilities.
- StandardScaler – Feature standardization.
- SimpleImputer – Missing-value handling.
- OneHotEncoder – Categorical encoding.
- Matplotlib/Seaborn – If used, for data visualization.

Q6. Is this project a machine learning model?

Answer:\
No. It is primarily an ETL and data preprocessing pipeline. It prepares data for machine learning models, but the README does not describe a trained or evaluated predictive model.

Q7. What is the difference between ETL and a machine learning pipeline?

Answer:\
An ETL pipeline focuses on extracting, cleaning, transforming, and storing data. A machine learning pipeline includes additional steps such as model training, prediction, and evaluation. My project mainly focuses on the data preparation stage.

Q8. What is the role of reproducibility in your project?

Answer:\
Reproducibility means that the same preprocessing steps can be applied consistently whenever the pipeline is executed. Scikit-learn pipelines help organize transformations into a structured workflow.

Q9. What problems does your project solve?

Answer:\
It addresses common data preparation problems such as missing values, inconsistent feature scales, categorical variables, and the need for separate training and testing datasets.

Q10. What is the final output of your project?

Answer:\
The pipeline saves processed datasets in the `data/processed/` directory:

- `X_train.csv`
- `X_test.csv`
- `y_train.csv`
- `y_test.csv`, when a target variable is available.

## Section 2: ETL Concepts and Data Extraction

Q11. What is data extraction?

Answer:\
Data extraction is the first stage of ETL. It involves collecting data from a source. In my project, raw real estate data is extracted from a CSV file using Pandas.

Q12. How do you read a CSV file in Python?

Answer:

```
import pandas as pddf = pd.read_csv("data/raw/input_data.csv")
```

The `read_csv()` function loads the CSV data into a Pandas DataFrame.

Q13. What is a Pandas DataFrame?

Answer:\
A DataFrame is a two-dimensional tabular data structure in Pandas. It stores data in rows and columns, similar to an Excel spreadsheet or database table.

Q14. How do you inspect a dataset after loading it?

Answer:

```
print(df.head())print(df.shape)print(df.info())print(df.describe())print(df.isnull().sum())
```

These commands help inspect the first records, dimensions, data types, statistical summaries, and missing values.

Q15. What is the difference between `head()` and `tail()`?

Answer:\
`head()` displays the first five rows by default, whereas `tail()` displays the last five rows by default.

Q16. What is data transformation?

Answer:\
Data transformation is the process of converting raw data into a suitable format for analysis or machine learning. In my project, it includes missing-value imputation, scaling, and encoding.

Q17. What is data loading in ETL?

Answer:\
Data loading is the final ETL stage. In my project, the processed training and testing datasets are saved as CSV files inside the `data/processed/` directory.

Q18. Why did you use CSV files?

Answer:\
CSV files are simple, lightweight, widely supported, and easy to read using Pandas. They are useful for storing structured tabular data.

## Section 3: Data Cleaning and Missing Values

Q19. What is data cleaning?

Answer:\
Data cleaning is the process of identifying and correcting problems in a dataset, such as missing values, duplicate records, inconsistent formats, and incorrect data types.

Q20. What are missing values?

Answer:\
Missing values are data entries that have no recorded value. They may occur because of incomplete forms, data collection errors, or unavailable information.

Q21. How does your pipeline handle missing numerical values?

Answer:\
According to the README, the pipeline uses mean imputation for numerical features. It replaces missing numerical values with the mean of the corresponding feature.

Q22. What is mean imputation?

Answer:\
Mean imputation replaces missing values with the arithmetic average of the available values in a numerical column.

Formula:

\\[ Mean = \frac{\sum\_{i=1}^{n}x_i}{n} \\]

Q23. What is mode imputation?

Answer:\
Mode imputation replaces missing categorical values with the most frequently occurring value in a column.

Q24. What is the difference between mean, median, and mode?

Answer:

| Method | Meaning             | Suitable for                                  |
| ------ | ------------------- | --------------------------------------------- |
| Mean   | Average value       | Numerical data with limited outlier influence |
| Median | Middle value        | Numerical data with outliers or skewness      |
| Mode   | Most frequent value | Categorical or discrete data                  |

Q25. Why can mean imputation be problematic?

Answer:\
Mean imputation can distort the original distribution and reduce variability. It can also be affected by outliers. Median imputation may be more appropriate for highly skewed numerical features.

Q26. What is `SimpleImputer`?

Answer:\
`SimpleImputer` is a Scikit-learn preprocessing class used to replace missing values using strategies such as mean, median, most frequent, or constant values.

Example:

```
from sklearn.impute import SimpleImputerimputer = SimpleImputer(strategy="mean")
```

Q27. What is an outlier?

Answer:\
An outlier is a value that differs significantly from most other observations in a dataset. In real estate data, an unusually expensive property or extremely large land area could be an outlier.

Q28. How can you detect outliers?

Answer:\
Outliers can be detected using box plots, scatter plots, statistical methods, and the Interquartile Range (IQR) method.

\\[ IQR = Q3-Q1 \\]

A common rule identifies values below \\(Q1-1.5(IQR)\\) or above \\(Q3+1.5(IQR)\\) as potential outliers.

## Section 4: Feature Scaling and Encoding

Q29. What is feature scaling?

Answer:\
Feature scaling is the process of adjusting numerical features to a comparable scale. It prevents features with large numerical ranges from dominating certain machine learning algorithms.

Q30. Why did you use StandardScaler?

Answer:\
I used `StandardScaler` to standardize numerical features. It transforms the features so that they have approximately zero mean and unit variance, based on the training data.

Q31. Explain the StandardScaler formula.

Answer:

\\[ Z = \frac{X-\mu}{\sigma} \\]

Where:

- \\(X\\) = Original value
- \\(\mu\\) = Mean of the feature
- \\(\sigma\\) = Standard deviation
- \\(Z\\) = Standardized value

Q32. What is the difference between StandardScaler and MinMaxScaler?

Answer:

| StandardScaler                            | MinMaxScaler                        |
| ----------------------------------------- | ----------------------------------- |
| Uses mean and standard deviation          | Uses minimum and maximum            |
| Centers data around zero                  | Usually scales data between 0 and 1 |
| Does not restrict values to a fixed range | Produces a fixed range              |
| Can be affected by outliers               | Highly sensitive to outliers        |

Q33. What is categorical encoding?

Answer:\
Categorical encoding converts non-numerical categories into numerical representations so that machine learning algorithms can process them.

Q34. What is OneHotEncoder?

Answer:\
`OneHotEncoder` is a Scikit-learn preprocessing tool that converts categorical values into separate binary columns.

For example:

| Condition | Excellent | Good | Fair |
| --------- | --------- | ---- | ---- |
| Excellent | 1         | 0    | 0    |
| Good      | 0         | 1    | 0    |
| Fair      | 0         | 0    | 1    |

Q35. Why is One-Hot Encoding useful?

Answer:\
It represents categories without assigning artificial numerical rankings to them. This is useful for nominal categories where one category is not inherently greater than another.

Q36. What is the difference between Label Encoding and One-Hot Encoding?

Answer:

- Label Encoding assigns an integer to each category.
- One-Hot Encoding creates separate binary columns for categories.

One-Hot Encoding is often preferable for nominal features because integer labels may accidentally imply an order.

Q37. What is a Scikit-learn Pipeline?

Answer:\
A Scikit-learn Pipeline combines multiple preprocessing or modeling steps into a single sequential workflow. It makes the process more organized, reusable, and reproducible.

Q38. What is a ColumnTransformer?

Answer:\
`ColumnTransformer` allows different preprocessing operations to be applied to different groups of columns. For example, numerical columns can use imputation and scaling, while categorical columns can use imputation and One-Hot Encoding.

## Section 5: Train-Test Split and Machine Learning Concepts

Q39. What is train-test splitting?

Answer:\
Train-test splitting divides a dataset into two parts. The training dataset is used to train a machine learning model, while the testing dataset is used to evaluate its performance on unseen data.

Q40. Why did you use an 80:20 split?

Answer:\
An 80:20 split provides 80% of the data for training and 20% for testing. It is a commonly used starting point that balances training data availability with independent evaluation.

Q41. What is `train_test_split()`?

Answer:\
It is a Scikit-learn function that randomly divides data into training and testing subsets.

Example:

```
from sklearn.model_selection import train_test_splitX_train, X_test, y_train, y_test = train_test_split(    X, y, test_size=0.2, random_state=42)
```

Q42. What is `random_state=42`?

Answer:\
`random_state` controls the random splitting process. Setting it to 42 makes the split reproducible across executions, provided the data and other settings remain unchanged. The number 42 has no special statistical significance.

Q43. What is the difference between X and y?

Answer:

- `X` represents independent variables or input features.
- `y` represents the dependent variable or target that the model tries to predict.

In this real estate project, `Sale_Price` may serve as the target variable if the pipeline is configured to predict property prices.

Q44. What is data leakage?

Answer:\
Data leakage occurs when information from the testing dataset or future information improperly influences model training. It can lead to misleadingly high evaluation results.

Q45. How can you prevent data leakage during preprocessing?

Answer:\
Split the dataset first, then fit preprocessing transformers only on the training data. Apply the fitted transformations to the testing data using `transform()`.

Q46. What is the difference between `fit()`, `transform()`, and `fit_transform()`?

Answer:

- `fit()` learns parameters from the data.
- `transform()` applies the learned transformation.
- `fit_transform()` performs both operations.

For example, a scaler learns the training data's mean and standard deviation during `fit()` and uses them during `transform()`.

## Section 6: Real Estate Dataset and Feature Engineering

Q47. What is a feature in machine learning?

Answer:\
A feature is an input variable used by a machine learning model to make predictions. Examples in my dataset include bedrooms, bathrooms, flat area, lot area, location, and house age.

Q48. What is a target variable?

Answer:\
A target variable is the value that a supervised machine learning model attempts to predict. In this project, `Sale_Price` can be used as the target for a property price prediction task.

Q49. Why is Sale_Price important?

Answer:\
Sale_Price represents the property's selling value. It can be used as the dependent variable in a regression problem to predict real estate prices.

Q50. Why are latitude and longitude useful in real estate analysis?

Answer:\
Latitude and longitude represent geographic coordinates. They help identify property locations and can support geographical analysis, location-based segmentation, and property price prediction.

Q51. What is feature engineering?

Answer:\
Feature engineering is the process of creating, modifying, or selecting input variables to improve the usefulness of data for machine learning.

Q52. What is the purpose of house age as a feature?

Answer:\
House age represents the age of a property in years. It can help a model identify relationships between property age and sale price.

Q53. What are zipcode groups?

Answer:\
Zipcode groups are location-based categories that represent geographical areas. They can help capture regional differences in property prices and market behavior.

Q54. What is the difference between a numerical feature and a categorical feature?

Answer:

- Numerical features represent measurable quantities, such as sale price, bedroom count, and property area.
- Categorical features represent groups or labels, such as property condition or location category.

Important project-specific point: Your README says the processed dataset contains 31 numerical columns, including already one-hot-encoded categorical indicators. Do not claim that the raw dataset contains only numerical features unless you verify the original CSV.

## Section 7: Scenario-Based and Advanced Questions

Q55. What happens if a new categorical value appears during prediction?

Answer:\
The README's suggested configuration uses:

```
OneHotEncoder(handle_unknown="ignore")
```

This allows the encoder to handle previously unseen categories without raising an error. The new category is represented without activating any of the known category columns.

Q56. What happens if the target column is missing?

Answer:\
According to the README, the pipeline checks for the target column and processes all columns as features if the target is unavailable. However, without a target variable, it cannot create supervised learning labels for regression or classification.

Q57. How would you handle a very large dataset?

Answer:\
I would consider reading the dataset in chunks, optimizing data types, removing unnecessary columns, and processing data in batches. Pandas supports chunk-based CSV reading through the `chunksize` parameter.

Q58. How would you improve this project?

Answer:\
I would improve it by adding automated data validation, logging, error handling, duplicate detection, feature selection, unit testing, and configurable preprocessing strategies. I could also integrate model training and evaluation after the ETL stage.

Q59. How would you use this pipeline for house price prediction?

Answer:\
I would use the processed training data to train a regression model, such as Linear Regression, Random Forest Regressor, or Gradient Boosting Regressor. Then I would evaluate its performance on the testing dataset using metrics such as MAE, MSE, RMSE, and R².

Q60. What did you learn from this project?

Answer:\
I learned how to build a modular data preprocessing workflow using Python and Scikit-learn. I gained practical understanding of CSV extraction, missing-value handling, feature scaling, categorical encoding, train-test splitting, and saving processed datasets for machine learning applications.

## Section 8: Important Practical Python Code Questions

These are especially useful in technical interviews because interviewers may ask you to write or explain code.

Q61. How do you find missing values in a DataFrame?

```
print(df.isnull().sum())
```

Q62. How do you remove duplicate rows?

```
df = df.drop_duplicates()
```

Q63. How do you select numerical columns?

```
numeric_features = df.select_dtypes(    include=["int64", "float64"]).columns
```

Q64. How do you select categorical columns?

```
categorical_features = df.select_dtypes(    include=["object", "category"]).columns
```

Q65. How do you standardize numerical data?

```
from sklearn.preprocessing import StandardScalerscaler = StandardScaler()X_train_scaled = scaler.fit_transform(X_train)X_test_scaled = scaler.transform(X_test)
```

Q66. How do you encode categorical data?

```
from sklearn.preprocessing import OneHotEncoderencoder = OneHotEncoder(handle_unknown="ignore")encoded_data = encoder.fit_transform(categorical_data)
```

Q67. How do you save a DataFrame as a CSV file?

```
df.to_csv("data/processed/output.csv", index=False)
```

Q68. How do you check the shape of a dataset?

```
print(df.shape)
```

Q69. How do you check the data types of columns?

```
print(df.dtypes)
```

Q70. How do you create a directory if it does not exist?

```
import osos.makedirs("data/processed", exist_ok=True)
```

## Section 9: Difficult Questions You Should Be Ready For

These questions expose whether you understand the actual implementation or have only memorized the README.

Q71. Why should you split the dataset before fitting the scaler?

Answer:\
Because fitting the scaler on the entire dataset allows information from the test set to influence the preprocessing parameters. The correct approach is to fit the scaler on training data and then transform both training and testing data.

Q72. If all your features are numerical after preprocessing, why do you need OneHotEncoder?

Answer:\
The original dataset may contain categorical features that need to be converted into numerical columns. After encoding, the resulting dataset contains numerical indicators. If the input dataset is already fully encoded, another encoding step may be unnecessary.

Q73. Does StandardScaler improve model accuracy automatically?

Answer:\
No. StandardScaler changes feature scales, not the underlying information. It can improve optimization or model performance for scale-sensitive algorithms, but it does not guarantee better accuracy for every model.

Q74. Can you use the same scaler for training and testing data?

Answer:\
Yes. The scaler should be fitted on the training dataset and then reused to transform the testing dataset. A separate scaler should not be fitted on the test data.

Q75. What is the difference between data preprocessing and feature engineering?

Answer:\
Data preprocessing prepares existing data by cleaning, scaling, encoding, and formatting it. Feature engineering creates or modifies variables to provide more useful information to a model.

Q76. What is the difference between regression and classification?

Answer:\
Regression predicts continuous numerical values, such as house prices. Classification predicts discrete categories, such as whether a property belongs to a particular price category.

Q77. Why is `Sale_Price` not supposed to be scaled together with the input features?

Answer:\
If `Sale_Price` is the target variable, it should be separated from the input features before feature preprocessing. Whether the target itself should be transformed depends on the modeling approach and evaluation requirements.

Q78. What happens if you accidentally include Sale_Price in X?

Answer:\
The model may use the actual answer as an input feature. This creates target leakage and produces misleadingly good results.

Q79. Why is a pipeline better than manually applying each preprocessing step?

Answer:\
A pipeline organizes transformations, improves consistency, reduces repetitive code, and helps prevent mistakes such as applying different preprocessing steps to training and testing data.

Q80. Is your project production-ready?

Answer:\
It is an educational ETL project demonstrating an automated preprocessing workflow. To make it production-ready, I would add stronger validation, logging, monitoring, configuration management, automated testing, and robust error handling.

## Critical points to verify in your actual code

Your README is not enough to answer every implementation question confidently. Check these details in `data_pipeline.py` before your interview:

1. Target detection: Does the code look for `Sale_Price` or a column literally named `target`? Your README mentions both.
2. Train-test splitting: Is the split performed before or after preprocessing?
3. Data leakage: Are the imputers and scalers fitted only on training data?
4. Categorical features: Does the raw CSV contain categorical columns, or are all 31 columns already numerical?
5. Column count: Are there exactly 31 columns before or after encoding?
6. Output files: Does the code save all four files even when no target column exists?
7. Missing values: Does it use mean and mode, as documented?
8. Reproducibility: Is `random_state=42` actually specified?

One technical correction worth remembering: The README's statement that all features are numerical conflicts slightly with its description of categorical encoding. This is not necessarily a code error—the raw data may have categorical columns that become numerical after encoding—but you must know which is true in your implementation.

My recommendation: Prepare Q1, Q2, Q3, Q21, Q26, Q29, Q30, Q34, Q37, Q39, Q45, Q47, Q51, Q58, Q71, and Q78 first. These cover the core concepts and the most likely technical follow-ups.
---


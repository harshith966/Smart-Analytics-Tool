# Dataset Information

The Smart Analytics Tool works with **any CSV file** — there is no fixed dataset.
Below are recommended sample datasets to test the app with.

---

## Recommended Sample Datasets

### 1. Supermarket Sales
A retail transactions dataset with numeric and categorical columns — great for testing all three chart types.
- **Link:** https://www.kaggle.com/datasets/aungpyaeap/supermarket-sales
- **Columns:** Branch, City, Customer type, Product line, Unit price, Quantity, Total, Rating
- **Rows:** 1,000

### 2. Iris Flower Dataset
Classic ML dataset with numeric measurements and a categorical species column.
- **Direct CSV:** https://raw.githubusercontent.com/mwaskom/seaborn-data/master/iris.csv
- **Columns:** sepal_length, sepal_width, petal_length, petal_width, species
- **Rows:** 150

### 3. Titanic Passenger Data
Mixed numeric and categorical columns; includes missing values for testing the Missing Value Analysis section.
- **Direct CSV:** https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv
- **Columns:** Survived, Pclass, Name, Sex, Age, SibSp, Parch, Fare, Embarked
- **Rows:** 891

### 4. World Happiness Report
Numeric-heavy dataset; ideal for scatter plots and histograms.
- **Link:** https://www.kaggle.com/datasets/unsdsn/world-happiness
- **Columns:** Country, Score, GDP per capita, Social support, Healthy life expectancy, etc.

---

## How to Use Your Own Dataset

Any CSV file with:
- A header row (column names in row 1)
- At least one numeric column (for histogram / scatter)
- Optionally one or more text/categorical columns (for bar chart)

...will work automatically with the tool.

---

## File Format Requirements

| Requirement | Detail |
|---|---|
| File type | `.csv` only |
| Encoding | UTF-8 recommended |
| Header row | Required (first row = column names) |
| Size | No hard limit; large files may be slow |

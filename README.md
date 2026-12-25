# Customer Reviews Data Cleaning Using Python & Pandas

## About the Project

For this project, I worked on a raw customer reviews dataset to understand how real-world data cleaning works.

While working with the data, I found several issues, such as duplicate records, inconsistent text values, incorrect date formats, missing values, invalid ratings, and messy numerical columns.

I used Python and Pandas to clean these issues and make the dataset more consistent and ready for further analysis.

My main goal was to get practical experience with data cleaning and understand how to handle messy datasets in real-world situations.

## Tools & Technologies

- Python
- Pandas
- NumPy
- Regular Expressions (Regex)

## Dataset Files

I worked with two CSV files:

- **customer_reviews.csv:** Contains customer reviews, ratings, product details, purchase information, and refund data.
- **product_master.csv:** Contains product IDs, list prices, and cost prices.

## What I Worked On

Here are the main cleaning tasks I performed during this project.

### 1. Handling Duplicates
- Checked for duplicate review records.
- Identified repeated review IDs.
- Checked duplicate product IDs in the product master dataset.

### 2. Cleaning Text Data
- Converted text values into lowercase.
- Removed unnecessary spaces.
- Standardized inconsistent city names.
- Corrected different spellings of payment modes, courier names, sales channels, and return statuses.

### 3. Cleaning Price and Numerical Columns
- Removed unnecessary currency symbols and special characters.
- Converted price values into numeric format.
- Cleaned quantity values, including text-based entries such as "one".
- Handled invalid and missing numerical values.

### 4. Date and Rating Standardization
- Converted review dates into a consistent datetime format.
- Corrected inconsistent rating formats.
- Checked whether ratings were within the expected 0–5 range.

### 5. Data Validation
- Standardized verified purchase values such as `y`, `n`, `1`, and `0`.
- Checked discount values and handled invalid percentages.
- Identified unrealistic customer ages.
- Cleaned seller IDs and support ticket formats.

### 6. Working with Multiple Datasets
- Cleaned product IDs in the product master table.
- Used Pandas `merge()` to connect product information with customer reviews.
- Added list price and cost price to the main dataset.
- Used merge validation to check the relationship between the two datasets.

### 7. Refund Data Cleaning
- Removed currency symbols and unnecessary characters.
- Handled invalid placeholder values.
- Converted refund amounts into numeric format.

## Pandas Concepts I Practiced

During this project, I worked with several useful Pandas functions:

- `read_csv()`
- `duplicated()`
- `drop_duplicates()`
- `str.lower()`
- `str.strip()`
- `str.replace()`
- `replace()`
- `to_datetime()`
- `to_numeric()`
- `fillna()`
- `merge()`
- `loc[]`
- `between()`

## Final Output

After completing the cleaning process, I exported the cleaned dataset into a new CSV file:

`customer_reviews_cleaned.csv`

The cleaned file is more consistent and can be used for further data analysis and visualization.

## What I Learned

This project helped me understand that data cleaning is not just about removing null values or duplicates. It also involves understanding the data, finding inconsistencies, applying suitable corrections, and validating the results.

I also got more comfortable working with Pandas, regular expressions, data type conversion, and merging multiple datasets.

## Conclusion

This was a practical learning project where I got the opportunity to work with messy data and apply different data-cleaning techniques using Python.

I plan to continue improving this project and explore further analysis using the cleaned dataset.

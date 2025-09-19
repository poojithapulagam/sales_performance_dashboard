# Data Download Instructions

## Superstore Dataset

### Download Source
- **Platform**: Kaggle
- **Dataset**: Superstore Sales Data
- **URL**: https://www.kaggle.com/datasets/vivek468/superstore-dataset-final

### Download Steps
1. Visit the Kaggle dataset page
2. Click "Download" button
3. Extract the ZIP file
4. Locate the CSV file (usually named `Superstore.csv` or `SampleSuperstore.csv`)
5. Rename the file to `superstore.csv`
6. Place the file in this `data/` directory

### Alternative Sources
If the Kaggle dataset is not available, you can use:
- **Tableau Sample Data**: Built-in Superstore dataset in Tableau
- **Power BI Sample Data**: Available in Power BI Desktop
- **Public Datasets**: Various retail datasets on GitHub or other platforms

### Dataset Information
- **Format**: CSV
- **Size**: ~1MB
- **Records**: ~10,000 rows
- **Columns**: 21 columns including:
  - Order ID, Order Date, Ship Date
  - Customer Name, Segment, Country, City, State, Region
  - Product ID, Category, Sub-Category, Product Name
  - Sales, Quantity, Discount, Profit
  - Ship Mode, Postal Code

### Data Quality
The dataset is clean and ready for analysis with:
- No missing values
- Consistent data formats
- Realistic business data
- Good variety in categories and regions

### File Structure After Download
```
data/
├── superstore.csv          # Original dataset
├── processed/              # Created after running preprocessing
│   ├── cleaned_data.csv
│   ├── product_metrics.csv
│   ├── category_metrics.csv
│   ├── regional_metrics.csv
│   └── time_metrics.csv
└── download_instructions.md
```

### Next Steps
After downloading the dataset:
1. Run `python scripts/data_preprocessing.py`
2. Run `python scripts/insights_analysis.py`
3. Open `notebooks/sales_analysis.ipynb` for interactive analysis
4. Import data into Tableau or Power BI for dashboard creation

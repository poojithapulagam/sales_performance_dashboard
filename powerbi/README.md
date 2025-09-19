# Power BI Dashboard Setup

This folder contains files and instructions for creating the Interactive Sales Performance Dashboard in Power BI.

## Files in this folder:
- `Sales_Dashboard.pbix` - Power BI report file
- `data_model_guide.md` - Data model and relationships guide
- `dax_formulas.md` - DAX formulas and calculations
- `visualization_guide.md` - Visualization setup instructions

## Dashboard Features:
1. **Executive Summary**: High-level KPIs and metrics
2. **Product Analysis**: Top products and performance metrics
3. **Geographic Analysis**: Regional and state performance
4. **Time Intelligence**: Trends and seasonality analysis
5. **Customer Insights**: Segmentation and behavior analysis
6. **Interactive Filters**: Slicers and cross-filtering

## Setup Instructions:

### 1. Data Import
- Import CSV files from `../data/processed/`
- Set up data refresh schedule
- Configure data types and formats

### 2. Data Model
Create relationships between tables:
- `cleaned_data` (Fact table)
- `product_metrics` (Dimension)
- `category_metrics` (Dimension)
- `regional_metrics` (Dimension)
- `time_metrics` (Dimension)

### 3. Key DAX Measures
Create these measures in Power BI:

```dax
Total Sales = SUM(cleaned_data[Sales])

Total Profit = SUM(cleaned_data[Profit])

Profit Margin = DIVIDE([Total Profit], [Total Sales], 0) * 100

Order Count = COUNTROWS(cleaned_data)

Average Order Value = DIVIDE([Total Sales], [Order Count], 0)

YoY Growth = 
VAR CurrentYear = CALCULATE([Total Sales], SAMEPERIODLASTYEAR(cleaned_data[Order Date]))
RETURN DIVIDE([Total Sales] - CurrentYear, CurrentYear, 0) * 100

Top 5 Products Revenue = 
CALCULATE(
    [Total Sales],
    TOPN(5, VALUES(cleaned_data[Product Name]), [Total Sales], DESC)
)

Customer Segment = 
IF([Total Sales] > 5000, "High Value",
   IF([Total Sales] > 2000, "Medium Value", "Low Value"))
```

### 4. Visualizations
- **KPI Cards**: Total Sales, Profit, Orders, AOV
- **Charts**: Bar charts, line charts, pie charts
- **Tables**: Product performance, regional analysis
- **Maps**: Geographic performance visualization
- **Slicers**: Date, region, category, customer segment

### 5. Dashboard Pages
1. **Overview**: Executive summary and key metrics
2. **Products**: Product performance and analysis
3. **Geography**: Regional and state analysis
4. **Time**: Trends and seasonality
5. **Customers**: Customer segmentation and behavior

### 6. Interactive Features
- Cross-filtering between visuals
- Drill-through capabilities
- Bookmark navigation
- Mobile-responsive design
- Export to PowerPoint/PDF

## Publishing and Sharing:
- Publish to Power BI Service
- Set up data refresh schedules
- Configure row-level security
- Share with stakeholders
- Create mobile app access

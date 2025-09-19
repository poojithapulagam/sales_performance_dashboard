# Tableau Dashboard Setup

This folder contains files and instructions for creating the Interactive Sales Performance Dashboard in Tableau.

## Files in this folder:
- `superstore_data.twbx` - Tableau workbook with pre-built dashboard
- `data_connection_guide.md` - Instructions for connecting to data sources
- `dashboard_requirements.md` - Detailed dashboard specifications

## Dashboard Features:
1. **Revenue Overview**: Total sales, profit, and key metrics
2. **Product Performance**: Top products and Pareto analysis
3. **Regional Analysis**: Sales performance by region and state
4. **Time Trends**: Monthly and quarterly sales trends
5. **Customer Segments**: Customer analysis and segmentation
6. **Interactive Filters**: Dynamic filtering for exploration

## Setup Instructions:

### 1. Data Connection
- Connect to the processed CSV files in `../data/processed/`
- Primary data source: `cleaned_data.csv`
- Supporting data: `product_metrics.csv`, `category_metrics.csv`, `regional_metrics.csv`

### 2. Key Calculations
Create these calculated fields in Tableau:

```tableau
// Profit Margin
[Profit] / [Sales] * 100

// Order Count
COUNT([Order ID])

// Average Order Value
SUM([Sales]) / COUNT([Order ID])

// Year-over-Year Growth
(SUM([Sales]) - LOOKUP(SUM([Sales]), -12)) / LOOKUP(SUM([Sales]), -12) * 100

// Customer Segment
IF [Customer Lifetime Value] > 5000 THEN "High Value"
ELSEIF [Customer Lifetime Value] > 2000 THEN "Medium Value"
ELSE "Low Value"
END
```

### 3. Dashboard Layout
- **Top Row**: Key metrics (KPI cards)
- **Middle Row**: Main visualizations (charts and graphs)
- **Bottom Row**: Detailed tables and filters
- **Side Panel**: Interactive filters and parameters

### 4. Color Scheme
- Primary: Blue (#1f77b4)
- Secondary: Orange (#ff7f0e)
- Success: Green (#2ca02c)
- Warning: Red (#d62728)
- Neutral: Gray (#7f7f7f)

### 5. Interactive Features
- Date range filter
- Region filter
- Category filter
- Customer segment filter
- Product search
- Drill-down capabilities

## Export Options:
- Export to Tableau Server/Online for sharing
- Export as PDF for static reports
- Export as image for presentations
- Create data extracts for offline use

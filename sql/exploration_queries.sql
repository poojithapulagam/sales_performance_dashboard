-- Sales Performance Dashboard - SQL Exploration Queries
-- These queries can be used for data exploration and validation

-- 1. Basic Dataset Overview
SELECT 
    COUNT(*) as total_orders,
    COUNT(DISTINCT "Product Name") as unique_products,
    COUNT(DISTINCT "Customer Name") as unique_customers,
    COUNT(DISTINCT "Category") as unique_categories,
    COUNT(DISTINCT "Region") as unique_regions,
    MIN("Order Date") as earliest_order,
    MAX("Order Date") as latest_order
FROM superstore;

-- 2. Revenue and Profit Summary
SELECT 
    ROUND(SUM("Sales"), 2) as total_sales,
    ROUND(SUM("Profit"), 2) as total_profit,
    ROUND(SUM("Quantity"), 0) as total_quantity,
    ROUND(AVG("Sales"), 2) as avg_order_value,
    ROUND((SUM("Profit") / SUM("Sales")) * 100, 2) as profit_margin_percent
FROM superstore;

-- 3. Top 10 Products by Sales Revenue
SELECT 
    "Product Name",
    "Category",
    "Sub-Category",
    ROUND(SUM("Sales"), 2) as total_sales,
    ROUND(SUM("Profit"), 2) as total_profit,
    SUM("Quantity") as total_quantity,
    COUNT(*) as order_count,
    ROUND(AVG("Sales"), 2) as avg_sales_per_order
FROM superstore
GROUP BY "Product Name", "Category", "Sub-Category"
ORDER BY total_sales DESC
LIMIT 10;

-- 4. Top 5 Products Driving Revenue (Pareto Analysis)
WITH product_sales AS (
    SELECT 
        "Product Name",
        SUM("Sales") as total_sales
    FROM superstore
    GROUP BY "Product Name"
),
cumulative_sales AS (
    SELECT 
        "Product Name",
        total_sales,
        ROUND((total_sales / SUM(total_sales) OVER()) * 100, 2) as sales_percentage,
        ROUND(SUM(total_sales) OVER(ORDER BY total_sales DESC ROWS UNBOUNDED PRECEDING) / SUM(total_sales) OVER() * 100, 2) as cumulative_percentage
    FROM product_sales
)
SELECT 
    "Product Name",
    ROUND(total_sales, 2) as total_sales,
    sales_percentage,
    cumulative_percentage
FROM cumulative_sales
WHERE cumulative_percentage <= 60
ORDER BY total_sales DESC;

-- 5. Category Performance Analysis
SELECT 
    "Category",
    ROUND(SUM("Sales"), 2) as total_sales,
    ROUND(SUM("Profit"), 2) as total_profit,
    SUM("Quantity") as total_quantity,
    COUNT(*) as order_count,
    ROUND(AVG("Sales"), 2) as avg_order_value,
    ROUND((SUM("Profit") / SUM("Sales")) * 100, 2) as profit_margin_percent,
    ROUND((SUM("Sales") / (SELECT SUM("Sales") FROM superstore)) * 100, 2) as sales_percentage
FROM superstore
GROUP BY "Category"
ORDER BY total_sales DESC;

-- 6. Regional Performance Analysis
SELECT 
    "Region",
    ROUND(SUM("Sales"), 2) as total_sales,
    ROUND(SUM("Profit"), 2) as total_profit,
    SUM("Quantity") as total_quantity,
    COUNT(*) as order_count,
    ROUND(AVG("Sales"), 2) as avg_order_value,
    ROUND((SUM("Profit") / SUM("Sales")) * 100, 2) as profit_margin_percent,
    ROUND((SUM("Sales") / (SELECT SUM("Sales") FROM superstore)) * 100, 2) as sales_percentage
FROM superstore
GROUP BY "Region"
ORDER BY total_sales DESC;

-- 7. Monthly Sales Trends
SELECT 
    EXTRACT(YEAR FROM "Order Date") as order_year,
    EXTRACT(MONTH FROM "Order Date") as order_month,
    ROUND(SUM("Sales"), 2) as monthly_sales,
    ROUND(SUM("Profit"), 2) as monthly_profit,
    SUM("Quantity") as monthly_quantity,
    COUNT(*) as order_count
FROM superstore
GROUP BY EXTRACT(YEAR FROM "Order Date"), EXTRACT(MONTH FROM "Order Date")
ORDER BY order_year, order_month;

-- 8. Quarterly Performance
SELECT 
    EXTRACT(YEAR FROM "Order Date") as order_year,
    EXTRACT(QUARTER FROM "Order Date") as order_quarter,
    ROUND(SUM("Sales"), 2) as quarterly_sales,
    ROUND(SUM("Profit"), 2) as quarterly_profit,
    SUM("Quantity") as quarterly_quantity,
    COUNT(*) as order_count
FROM superstore
GROUP BY EXTRACT(YEAR FROM "Order Date"), EXTRACT(QUARTER FROM "Order Date")
ORDER BY order_year, order_quarter;

-- 9. Customer Analysis - Top Customers
SELECT 
    "Customer Name",
    "Segment",
    ROUND(SUM("Sales"), 2) as total_sales,
    ROUND(SUM("Profit"), 2) as total_profit,
    COUNT(*) as order_count,
    ROUND(AVG("Sales"), 2) as avg_order_value,
    MIN("Order Date") as first_order_date,
    MAX("Order Date") as last_order_date
FROM superstore
GROUP BY "Customer Name", "Segment"
ORDER BY total_sales DESC
LIMIT 20;

-- 10. Customer Segment Performance
SELECT 
    "Segment",
    COUNT(DISTINCT "Customer Name") as customer_count,
    ROUND(SUM("Sales"), 2) as total_sales,
    ROUND(SUM("Profit"), 2) as total_profit,
    COUNT(*) as total_orders,
    ROUND(AVG("Sales"), 2) as avg_order_value,
    ROUND((SUM("Profit") / SUM("Sales")) * 100, 2) as profit_margin_percent
FROM superstore
GROUP BY "Segment"
ORDER BY total_sales DESC;

-- 11. Product Sub-Category Analysis
SELECT 
    "Category",
    "Sub-Category",
    ROUND(SUM("Sales"), 2) as total_sales,
    ROUND(SUM("Profit"), 2) as total_profit,
    SUM("Quantity") as total_quantity,
    COUNT(*) as order_count,
    ROUND(AVG("Sales"), 2) as avg_order_value,
    ROUND((SUM("Profit") / SUM("Sales")) * 100, 2) as profit_margin_percent
FROM superstore
GROUP BY "Category", "Sub-Category"
ORDER BY "Category", total_sales DESC;

-- 12. State-wise Performance (Top 15)
SELECT 
    "State",
    "Region",
    ROUND(SUM("Sales"), 2) as total_sales,
    ROUND(SUM("Profit"), 2) as total_profit,
    COUNT(*) as order_count,
    ROUND(AVG("Sales"), 2) as avg_order_value
FROM superstore
GROUP BY "State", "Region"
ORDER BY total_sales DESC
LIMIT 15;

-- 13. Shipping Analysis
SELECT 
    "Ship Mode",
    COUNT(*) as order_count,
    ROUND(SUM("Sales"), 2) as total_sales,
    ROUND(AVG("Sales"), 2) as avg_order_value,
    ROUND((COUNT(*) * 100.0 / (SELECT COUNT(*) FROM superstore)), 2) as order_percentage
FROM superstore
GROUP BY "Ship Mode"
ORDER BY total_sales DESC;

-- 14. Year-over-Year Growth Analysis
WITH yearly_sales AS (
    SELECT 
        EXTRACT(YEAR FROM "Order Date") as order_year,
        ROUND(SUM("Sales"), 2) as yearly_sales,
        ROUND(SUM("Profit"), 2) as yearly_profit,
        COUNT(*) as yearly_orders
    FROM superstore
    GROUP BY EXTRACT(YEAR FROM "Order Date")
)
SELECT 
    order_year,
    yearly_sales,
    yearly_profit,
    yearly_orders,
    LAG(yearly_sales) OVER (ORDER BY order_year) as prev_year_sales,
    ROUND(((yearly_sales - LAG(yearly_sales) OVER (ORDER BY order_year)) / LAG(yearly_sales) OVER (ORDER BY order_year)) * 100, 2) as sales_growth_percent
FROM yearly_sales
ORDER BY order_year;

-- 15. Profitability Analysis by Product
SELECT 
    "Product Name",
    "Category",
    ROUND(SUM("Sales"), 2) as total_sales,
    ROUND(SUM("Profit"), 2) as total_profit,
    ROUND((SUM("Profit") / SUM("Sales")) * 100, 2) as profit_margin_percent,
    CASE 
        WHEN (SUM("Profit") / SUM("Sales")) * 100 > 20 THEN 'High Profit'
        WHEN (SUM("Profit") / SUM("Sales")) * 100 > 10 THEN 'Medium Profit'
        ELSE 'Low Profit'
    END as profitability_tier
FROM superstore
GROUP BY "Product Name", "Category"
HAVING SUM("Sales") > 1000  -- Filter for products with significant sales
ORDER BY profit_margin_percent DESC;

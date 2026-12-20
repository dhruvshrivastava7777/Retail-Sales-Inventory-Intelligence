

WITH product_sales AS (
    SELECT
        product_id,
        SUM(units_sold) AS total_units_sold
    FROM retail_inventory
    GROUP BY product_id
)
SELECT
    product_id,
    total_units_sold,
    DENSE_RANK() OVER (
        ORDER BY total_units_sold DESC
    ) AS sales_rank
FROM product_sales
ORDER BY sales_rank;


#2


WITH category_product_sales AS (
    SELECT
        category,
        product_id,
        SUM(units_sold) AS total_units_sold
    FROM retail_inventory
    GROUP BY category, product_id
)
SELECT
    category,
    product_id,
    total_units_sold,
    ROW_NUMBER() OVER (
        PARTITION BY category
        ORDER BY total_units_sold DESC, product_id
    ) AS category_rank
FROM category_product_sales
ORDER BY category, category_rank;


-- Query 3: Monthly Sales and Running Total

WITH monthly_sales AS (
    SELECT
        DATE_TRUNC('month', date)::DATE AS sales_month,
        SUM(units_sold) AS monthly_units_sold
    FROM retail_inventory
    GROUP BY DATE_TRUNC('month', date)
)
SELECT
    sales_month,
    monthly_units_sold,
    SUM(monthly_units_sold) OVER (
        ORDER BY sales_month
    ) AS cumulative_units_sold
FROM monthly_sales
ORDER BY sales_month;

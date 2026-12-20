
CREATE TABLE retail_inventory (
    date DATE,
    store_id VARCHAR(20),
    product_id VARCHAR(20),
    category VARCHAR(50),
    region VARCHAR(50),
    inventory_level INTEGER,
    units_sold INTEGER,
    units_ordered INTEGER,
    demand_forecast NUMERIC(12,2),
    price NUMERIC(12,2),
    discount NUMERIC(10,2),
    weather_condition VARCHAR(50),
    holiday_promotion INTEGER,
    competitor_pricing NUMERIC(12,2),
    seasonality VARCHAR(50)
);

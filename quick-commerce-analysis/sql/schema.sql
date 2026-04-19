-- DROP DATABASE quick_commerce_analysis; 
CREATE DATABASE quick_commerce_analysis;
USE quick_commerce_analysis;
CREATE TABLE quick_commerce_orders (
    order_id INT PRIMARY KEY,
    customer_id INT,
    distance_km FLOAT,
    order_value FLOAT,
    city VARCHAR(30),
    delivery_partner VARCHAR(10),
    payment_method VARCHAR(10),
    product_category VARCHAR(20),
    weather VARCHAR(10),
    traffic_level VARCHAR(10)
);

SELECT * FROM quick_commerce_analysis.quick_commerce_orders LIMIT 5;

SELECT count(*) from quick_commerce_analysis.quick_commerce_orders;








CREATE TABLE sales_data (
    id INT AUTO_INCREMENT PRIMARY KEY,

    -- Dates --
    date DATETIME,
    years INT,
    months VARCHAR(15),
    days INT,

    -- products --
    product_name VARCHAR(100),
    price DECIMAL(10, 2),
    quantity_sold INT,
    sales DECIMAL(12, 2),
    discounts DECIMAL(5,2),
    revenue DECIMAL(12,2),

    -- countries --
    countries VARCHAR(100),
    zip_code VARCHAR(20)
);
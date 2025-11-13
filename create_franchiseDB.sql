-- *************************************************************
-- This script creates the database franchise_db
-- and all the tables required
-- *************************************************************

-- Create and select the database

DROP DATABASE IF EXISTS franchise_db;
CREATE DATABASE franchise_db;
USE franchise_db;


-- Create all the tables

CREATE TABLE franchisor(
    franchisor_id INT PRIMARY KEY AUTO_INCREMENT,
    name  VARCHAR(100) NOT NULL,
    phone VARCHAR(20)  NOT NULL UNIQUE,
    email VARCHAR(50)  NOT NULL UNIQUE
);

CREATE TABLE franchisee(
    franchisee_id INT          PRIMARY KEY AUTO_INCREMENT,
    name          VARCHAR(100) NOT NULL UNIQUE,
    phone         VARCHAR(20)  NOT NULL UNIQUE,
    email         VARCHAR(50)  NOT NULL UNIQUE
);

CREATE TABLE franchise_agreement(
    agreement_id  INT PRIMARY KEY AUTO_INCREMENT,
    start_date    DATE NOT NULL,
    end_date      DATE,
    royalty_rate  INT  NOT NULL CHECK (royalty_rate >= 0 AND royalty_rate <= 100),
    franchisor_id INT  NOT NULL,
    franchisee_id INT  NOT NULL,
    FOREIGN KEY (franchisor_id) REFERENCES franchisor(franchisor_id), -- Signs relationship
    FOREIGN KEY (franchisee_id) REFERENCES franchisee(franchisee_id)  -- Enters relationship
);

CREATE TABLE store(
    store_id      INT PRIMARY KEY AUTO_INCREMENT,
    address       VARCHAR(100) NOT NULL,
    city          VARCHAR(50)  NOT NULL,
    province      VARCHAR(50)  NOT NULL,
    postal_code   VARCHAR(10)  NOT NULL,
    phone         VARCHAR(20)  NOT NULL  UNIQUE,
    email         VARCHAR(50)  NOT NULL  UNIQUE,
    franchisee_id INT          NOT NULL,
    FOREIGN KEY (franchisee_id) REFERENCES franchisee(franchisee_id) -- Owns relationship
);

CREATE TABLE employee(
    employee_id INT PRIMARY KEY AUTO_INCREMENT,
    name     VARCHAR(100) NOT NULL,
    position VARCHAR(20)  NOT NULL,
    salary   INT          NOT NULL  CHECK (salary > 0),
    store_id INT          NOT NULL,
    FOREIGN KEY (store_id) REFERENCES store(store_id) -- Employs relationship
);

CREATE TABLE product(
    product_id INT PRIMARY KEY AUTO_INCREMENT,
    name  VARCHAR(20) NOT NULL UNIQUE,
    price INT         NOT NULL CHECK (price > 0)
);

-- Multivalued attribute of product
CREATE TABLE ingredient(
    product_id INT NOT NULL,
    ingredient VARCHAR(15) NOT NULL,
    PRIMARY KEY (product_id, ingredient),
    FOREIGN KEY (product_id) REFERENCES product(product_id)
);

CREATE TABLE inventory(
    inventory_id INT PRIMARY KEY AUTO_INCREMENT,
    quantity   INT NOT NULL CHECK (quantity >= 0),
    store_id   INT NOT NULL,
    product_id INT NOT NULL,
    FOREIGN KEY (store_id) REFERENCES store(store_id),
    FOREIGN KEY (product_id) REFERENCES product(product_id)
);

CREATE TABLE orders(
    order_id INT PRIMARY KEY AUTO_INCREMENT,
    order_date_time DATETIME(0),
    total_amount    INT      NOT NULL CHECK(total_amount > 0),
    store_id        INT      NOT NULL,
    FOREIGN KEY (store_id) REFERENCES store(store_id) -- PlacedAt relationship
);

CREATE TABLE order_item(
    order_id   INT NOT NULL,
    product_id INT NOT NULL,
    quantity   INT NOT NULL CHECK (quantity > 0),
    unit_price INT NOT NULL CHECK (unit_price > 0),
    PRIMARY KEY (order_id, product_id),
    FOREIGN KEY (order_id) REFERENCES orders(order_id),
    FOREIGN KEY (product_id) REFERENCES product(product_id)
);

CREATE TABLE payment(
    payment_id INT PRIMARY KEY AUTO_INCREMENT,
    payment_date_time DATETIME,
    amount INT NOT NULL CHECK (amount > 0),
    method VARCHAR(10) NOT NULL,
    order_id INT NOT NULL,
    FOREIGN KEY (order_id) REFERENCES orders(order_id) -- PaidBy relationship
);

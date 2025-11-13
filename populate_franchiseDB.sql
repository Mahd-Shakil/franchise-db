-- *************************************************************
-- This script populates all the tables with sample data
-- *************************************************************

-- Franchisors
INSERT INTO franchisor (name, phone, email) VALUES
('FastFood Inc', '111-222-3333', 'contact@fastfood.com'),
('CoffeeKing', '222-333-4444', 'info@coffeeking.com'),
('PizzaWorld', '555-000-1111', 'info@pizzaworld.com'),
('SmoothieStop', '555-000-2222', 'support@smoothiestop.com');

-- Franchisees
INSERT INTO franchisee (name, phone, email) VALUES
('Alice Johnson', '333-444-5555', 'alice@example.com'),
('Bob Smith', '444-555-6666', 'bob@example.com'),
('Charlie Brown', '555-555-7777', 'charlie@franchise.com'),
('Diana Green', '555-555-8888', 'diana@franchise.com'),
('Ethan White', '555-555-9999', 'ethan@franchise.com');

-- Franchise Agreements
INSERT INTO franchise_agreement (start_date, end_date, royalty_rate, franchisor_id, franchisee_id) VALUES
('2024-01-01', '2029-01-01', 10, 1, 1),
('2023-06-01', '2028-06-01', 12, 2, 2),
('2024-05-01', '2029-05-01', 8, 3, 3),
('2025-01-01', '2030-01-01', 9, 4, 4),
('2023-03-01', '2028-03-01', 10, 1, 5);

-- Stores
INSERT INTO store (address, city, province, postal_code, phone, email, franchisee_id) VALUES
('123 Main St', 'Toronto', 'Ontario', 'M1A1A1', '555-123-4567', 'store1@fastfood.com', 1),
('456 Queen St', 'Vancouver', 'British Columbia', 'V2B2B2', '555-234-5678', 'store2@coffeeking.com', 2),
('789 King St', 'Ottawa', 'Ontario', 'K1A0A1', '555-345-6789', 'store3@pizzaworld.com', 3),
('101 Wellington Rd', 'Calgary', 'Alberta', 'T2P3C3', '555-456-7890', 'store4@smoothiestop.com', 4),
('202 Bay St', 'Montreal', 'Quebec', 'H2Y1C6', '555-567-8901', 'store5@fastfood.com', 5),
('303 Granville St', 'Vancouver', 'British Columbia', 'V5K0A1', '555-678-9012', 'store6@pizzaworld.com', 3),
('404 Bank St', 'Ottawa', 'Ontario', 'K1P5E5', '555-789-0123', 'store7@smoothiestop.com', 4);

-- Employees
INSERT INTO employee (name, position, salary, store_id) VALUES
('John Doe', 'Manager', 60000, 1),
('Jane Roe', 'Cashier', 40000, 1),
('Mark Rober', 'Barista', 35000, 2),
('Arthur Smith', 'Assistant Manager', 45000, 2),
('Noah Black', 'Manager', 62000, 3),
('Olivia Gray', 'Cashier', 40000, 3),
('Liam Brown', 'Cook', 35000, 3),
('Sophia Clark', 'Manager', 65000, 4),
('Mason Lee', 'Cashier', 42000, 4),
('Ava Moore', 'Server', 37000, 5),
('Isabella Diaz', 'Manager', 70000, 6),
('James King', 'Barista', 38000, 6),
('Emily Evans', 'Cashier', 39000, 7),
('Henry Ford', 'Server', 36000, 7);

-- Products
INSERT INTO product (name, price) VALUES
('Burger', 10),
('Fries', 5),
('Coffee', 3),
('Donut', 2),
('Pepperoni Pizza', 15),
('Veggie Pizza', 13),
('Smoothie', 6),
('Sandwich', 7),
('Latte', 5),
('Muffin', 3);

-- Ingredients
INSERT INTO ingredient (product_id, ingredient) VALUES
(1, 'Beef'), (1, 'Bun'), (1, 'Lettuce'), (1, 'Tomato'),
(2, 'Potato'), (2, 'Salt'), (2, 'Oil'),
(3, 'Coffee Beans'), (3, 'Water'), (3, 'Milk'),
(4, 'Flour'), (4, 'Sugar'), (4, 'Yeast'),
(5, 'Espresso'), (5, 'Milk'), (5, 'Sugar'),
(6, 'Flour'), (6, 'Egg'), (6, 'Sugar'),
(7, 'Banana'), (7, 'Yogurt'), (7, 'Honey'),
(8, 'Bread'), (8, 'Lettuce'), (8, 'Turkey');

-- Inventory
INSERT INTO inventory (quantity, store_id, product_id) VALUES
(50, 1, 1),
(100, 1, 2),
(200, 2, 3),
(150, 2, 4),
(100, 3, 5), (80, 3, 6),
(120, 4, 7), (90, 4, 8),
(150, 5, 1), (140, 5, 2),
(200, 6, 1), (180, 6, 2), (160, 6, 8),
(100, 7, 5), (120, 7, 6), (130, 7, 7);

-- Orders
INSERT INTO orders (order_date_time, total_amount, store_id) VALUES
('2025-09-23 12:30:00', 25, 1),
('2025-09-23 13:00:00', 4, 2),
('2025-09-24 11:00:00', 30, 3),
('2025-09-24 12:15:00', 20, 3),
('2025-09-25 10:30:00', 15, 4),
('2025-09-25 13:20:00', 35, 5),
('2025-09-25 18:45:00', 40, 6),
('2025-09-26 09:30:00', 25, 7),
('2025-09-26 14:00:00', 28, 7);


-- Order Items
INSERT INTO order_item (order_id, product_id, quantity, unit_price) VALUES
(1, 1, 2, 10),
(1, 2, 1, 5),
(2, 4, 2, 2),
(3, 5, 2, 5),
(3, 6, 2, 3),
(4, 7, 3, 6),
(4, 8, 1, 7),
(5, 1, 2, 15),
(5, 2, 1, 13),
(6, 1, 1, 15),
(6, 8, 1, 7),
(7, 5, 2, 5),
(7, 6, 1, 3);

-- Payments
INSERT INTO payment (payment_date_time, amount, method, order_id) VALUES
('2025-09-23 12:35:00', 25, 'cash', 1),
('2025-09-23 13:05:00', 4, 'card', 2),
('2025-09-24 11:05:00', 30, 'card', 3),
('2025-09-24 12:20:00', 20, 'cash', 4),
('2025-09-25 10:35:00', 15, 'card', 5),
('2025-09-25 13:25:00', 35, 'cash', 6),
('2025-09-25 18:50:00', 40, 'card', 7),
('2025-09-26 09:35:00', 25, 'cash', 8),
('2025-09-26 14:05:00', 28, 'card', 9);
















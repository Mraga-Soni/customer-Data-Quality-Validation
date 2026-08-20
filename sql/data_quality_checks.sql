-- ==========================================
-- CUSTOMER DATA QUALITY VALIDATION
-- ==========================================

-- 1. Check total records

SELECT COUNT(*) AS total_records
FROM customers;


-- 2. Check missing customer names

SELECT *
FROM customers
WHERE customer_name IS NULL
   OR customer_name = '';


-- 3. Check duplicate customer IDs

SELECT
    customer_name,
    COUNT(*) AS record_count
FROM customers
GROUP BY customer_name
HAVING COUNT(*) > 1;


-- 4. Check invalid ages

SELECT *
FROM customers
WHERE age < 18
   OR age > 100;


-- 5. Check Email Foramt

SELECT *
FROM customers
WHERE email IS NULL
   OR email = ''
   OR email NOT LIKE '%@%.%';


-- 6. Check duplicate emails

SELECT
    LOWER(email) AS email,
    COUNT(*) AS record_count
FROM customers
GROUP BY LOWER(email)
HAVING COUNT(*) > 1;


-- 7. Check  Invalid phone numbers
SELECT *
FROM customers
WHERE phone IS NULL
   OR phone NOT REGEXP '^[0-9]{10}$';


-- 8. Check invalid statuses

SELECT *
FROM customers
WHERE LOWER(status)
NOT IN ('active', 'inactive');


-- 9. Check suspicious transactions

SELECT *
FROM customers
WHERE purchase_amount > 100000;


-- 10. Check negative transactions

SELECT *
FROM customers
WHERE purchase_amount < 0;


-- 11. Check country values

SELECT
    country,
    COUNT(*) AS record_count
FROM customers
GROUP BY country;


-- 12. Find customers with multiple QA issues

SELECT *
FROM customers
WHERE customer_name IS NULL
   OR customer_name = ''
   OR email IS NULL
   OR email = ''
   OR email NOT LIKE '%@%.%'
   OR phone IS NULL
   OR phone NOT REGEXP '^[0-9]{10}$'
   OR age < 18
   OR age > 100
   OR purchase_amount < 0
   OR LOWER(status) NOT IN ('active', 'inactive')
   OR purchase_amount > 100000;
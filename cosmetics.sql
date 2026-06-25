CREATE DATABASE cosmeticdb;
USE cosmeticdb;
SELECT COUNT(*) AS TotalProducts
FROM cosmetics_cleaned;
SELECT COUNT(DISTINCT Brand) AS TotalBrands
FROM cosmetics_cleaned;
SELECT ROUND(AVG(Price),2) AS AveragePrice
FROM cosmetics_cleaned;
SELECT ROUND(AVG(`Rank`), 2) AS AverageRating
FROM cosmetics_cleaned;
SELECT Brand, COUNT(*) AS ProductCount
FROM cosmetics_cleaned
GROUP BY Brand
ORDER BY ProductCount DESC
LIMIT 10;
SELECT Name, Brand, `Rank`
FROM cosmetics_cleaned
ORDER BY `Rank` DESC
LIMIT 10;
SELECT Name, Brand, Price
FROM cosmetics_cleaned
ORDER BY Price DESC
LIMIT 10;
SELECT Label, COUNT(*) AS ProductCount
FROM cosmetics_cleaned
GROUP BY Label
ORDER BY ProductCount DESC;
-- import_data.sql

\copy Adult_Income FROM 'C:/path/to/Adult_income.csv' DELIMITER ',' CSV HEADER;

-- Import entry check
SELECT COUNT(*) FROM Adult_Income;
SELECT * FROM Adult_Income LIMIT 5;
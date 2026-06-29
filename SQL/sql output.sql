CREATE TABLE system_access_logs (

    login_time TIMESTAMP,
    user_id VARCHAR(50),
    ip_address VARCHAR(100),
    country VARCHAR(100),
    device_type VARCHAR(100),
    login_status VARCHAR(20)

);



SELECT * FROM system_access_logs LIMIT 10;

SELECT country, COUNT(*) 
FROM system_access_logs
GROUP BY country;


SELECT login_status, COUNT(*)
FROM system_access_logs
GROUP BY login_status;

SELECT *
FROM system_access_logs
WHERE country != 'US'
LIMIT 100;

SELECT device_type, COUNT(*)
FROM system_access_logs
GROUP BY device_type;

SELECT status, COUNT(*)
FROM hr_master_data
GROUP BY status;
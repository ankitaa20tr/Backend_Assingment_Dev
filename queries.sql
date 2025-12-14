-- Total number of passengers
SELECT COUNT(*) AS total_passengers
FROM passengers;

-- Average age of passengers
SELECT AVG(age) AS average_age
FROM passengers
WHERE age IS NOT NULL;

-- Average fare paid
SELECT AVG(fare) AS average_fare
FROM tickets;

-- Passenger details with embarkation info
SELECT
    p.passenger_id,
    p.name,
    p.sex,
    e.embark_name
FROM passengers p
JOIN embarkation e
ON p.embark_code = e.embark_code;

-- Passenger with ticket fare
SELECT
    p.name,
    t.ticket_number,
    t.fare
FROM passengers p
JOIN tickets t
ON p.ticket_id = t.ticket_id;

-- Number of passengers per embarkation port
SELECT
    e.embark_name,
    COUNT(p.passenger_id) AS passenger_count
FROM passengers p
JOIN embarkation e
ON p.embark_code = e.embark_code
GROUP BY e.embark_name;

-- Survival rate by passenger class
SELECT
    passenger_class,
    AVG(CASE WHEN survived THEN 1 ELSE 0 END) AS survival_rate
FROM passengers
GROUP BY passenger_class;


-- Detect duplicate passengers
SELECT passenger_id, COUNT(*)
FROM passengers
GROUP BY passenger_id
HAVING COUNT(*) > 1;

-- Find passengers with missing age
SELECT passenger_id, name
FROM passengers
WHERE age IS NULL;

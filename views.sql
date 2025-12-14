-- View: Passenger Summary
CREATE OR REPLACE VIEW passenger_summary AS
SELECT
    p.passenger_id,
    p.name,
    p.sex,
    p.age,
    p.survived,
    p.passenger_class,
    e.embark_name
FROM passengers p
JOIN embarkation e
ON p.embark_code = e.embark_code;

-- View: Survival Statistics
CREATE OR REPLACE VIEW survival_stats AS
SELECT
    passenger_class,
    COUNT(*) AS total_passengers,
    SUM(CASE WHEN survived THEN 1 ELSE 0 END) AS survived_count
FROM passengers
GROUP BY passenger_class;

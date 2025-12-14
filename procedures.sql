-- Stored procedure to get passengers by class
CREATE OR REPLACE FUNCTION get_passengers_by_class(p_class INT)
RETURNS TABLE (
    passenger_id INT,
    name VARCHAR,
    survived BOOLEAN
)
AS $$
BEGIN
    RETURN QUERY
    SELECT passenger_id, name, survived
    FROM passengers
    WHERE passenger_class = p_class;
END;
$$ LANGUAGE plpgsql;

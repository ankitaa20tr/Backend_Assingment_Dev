CREATE TABLE embarkation (
    embark_code CHAR(1) PRIMARY KEY,
    embark_name VARCHAR(50) NOT NULL
);

CREATE TABLE cabins (
    cabin_id SERIAL PRIMARY KEY,
    cabin_code VARCHAR(10) UNIQUE
);

CREATE TABLE tickets (
    ticket_id SERIAL PRIMARY KEY,
    ticket_number VARCHAR(50) UNIQUE NOT NULL,
    fare NUMERIC(10,2) CHECK (fare >= 0)
);

CREATE TABLE passengers (
    passenger_id INTEGER PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    sex VARCHAR(10) CHECK (sex IN ('male', 'female')),
    age INTEGER CHECK (age >= 0),
    survived BOOLEAN NOT NULL,
    passenger_class INTEGER CHECK (passenger_class IN (1,2,3)),
    ticket_id INTEGER REFERENCES tickets(ticket_id),
    cabin_id INTEGER REFERENCES cabins(cabin_id),
    embark_code CHAR(1) REFERENCES embarkation(embark_code)
);

CREATE INDEX idx_passengers_ticket_id ON passengers(ticket_id);
CREATE INDEX idx_passengers_embark_code ON passengers(embark_code);

CREATE TABLE races (
    race_id VARCHAR(12) PRIMARY KEY,
    race_date DATE,
    venue VARCHAR(50),
    distance_m INT CHECK (distance_m IN (100, 200))
);

CREATE TABLE athlete_results (
    result_id INTEGER PRIMARY KEY,
    race_id VARCHAR(12) NOT NULL,
    athlete_id VARCHAR(12) NOT NULL,
    actual_time_s DECIMAL(7,3),
    ai_time_s DECIMAL(7,3),
    actual_rank INT,
    ai_rank INT,
    lighting VARCHAR(20),
    occlusion VARCHAR(20),
    camera_angle VARCHAR(30),
    tracking_confidence DECIMAL(5,3),
    detection_success BOOLEAN,
    FOREIGN KEY (race_id) REFERENCES races(race_id),
    UNIQUE (race_id, athlete_id)
);

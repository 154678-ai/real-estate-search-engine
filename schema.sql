CREATE TABLE properties (
    id            INTEGER PRIMARY KEY AUTOINCREMENT,
    city          TEXT NOT NULL,
    neighborhood  TEXT NOT NULL,
    type          TEXT NOT NULL,
    purpose       TEXT NOT NULL,
    area          REAL NOT NULL,
    rooms         INTEGER,
    price         REAL NOT NULL,
    created_at    TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE features (
    id    INTEGER PRIMARY KEY AUTOINCREMENT,
    name  TEXT NOT NULL UNIQUE
);

CREATE TABLE property_features (
    property_id  INTEGER NOT NULL,
    feature_id   INTEGER NOT NULL,
    PRIMARY KEY (property_id, feature_id),
    FOREIGN KEY (property_id) REFERENCES properties(id) ON DELETE CASCADE,
    FOREIGN KEY (feature_id)  REFERENCES features(id)   ON DELETE CASCADE
);

CREATE INDEX idx_properties_city ON properties(city);
CREATE INDEX idx_properties_neighborhood ON properties(neighborhood);
CREATE INDEX idx_properties_type ON properties(type);
CREATE INDEX idx_properties_purpose ON properties(purpose);

INSERT INTO features (name) VALUES
    ('حوش'), ('مصعد'), ('موقف'), ('مسبح'),
    ('غرفة خادمة'), ('مجلس'), ('دخول خاص'), ('إطلالة بحرية');


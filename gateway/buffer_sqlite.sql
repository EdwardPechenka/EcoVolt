CREATE TABLE IF NOT EXISTS offline_telemetry_buffer (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    device_mac TEXT NOT NULL,
    power_watts REAL NOT NULL,
    recorded_at TEXT NOT NULL,
    synced INTEGER DEFAULT 0
);
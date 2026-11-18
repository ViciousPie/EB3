import os
import sqlite3

os.makedirs("instance", exist_ok=True)
DB_PATH = os.path.join("instance", "recruitment.db")

def seed():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("PRAGMA foreign_keys = ON;")

    cursor.executescript("""
        DROP TABLE IF EXISTS participant_profiles;
        DROP TABLE IF EXISTS users;

        CREATE TABLE users (
            user_id INTEGER PRIMARY KEY AUTOINCREMENT,
            email TEXT UNIQUE NOT NULL,
            role TEXT NOT NULL CHECK(role IN ('admin', 'researcher', 'participant')),
            is_verified INTEGER DEFAULT 0
        );

        CREATE TABLE participant_profiles (
            profile_id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER UNIQUE NOT NULL,
            age INTEGER NOT NULL,
            gender TEXT,
            location TEXT,
            eligibility_tags TEXT,
            is_searchable INTEGER DEFAULT 1,
            FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE CASCADE
        );
    """)

    # Inserting users
    users = [
        (1, "dr.smith@newcastle.ac.uk", "researcher", 1),
        (2, "p1@example.com", "participant", 1),
        (3, "p2@example.com", "participant", 1),
        (4, "p3@example.com", "participant", 1),
        (5, "p4@example.com", "participant", 1),
        (6, "p5@example.com", "participant", 1),
    ]
    cursor.executemany("INSERT INTO users (user_id, email, role, is_verified) VALUES (?, ?, ?, ?);", users)

    # Inserting participant profiles
    profiles = [
        (2, 68, "Female", "Newcastle", "over-60, non-smoker, english-fluent", 1),
        (3, 72, "Male", "Newcastle", "over-60, glasses-wearer, english-fluent", 1),
        (4, 24, "Female", "London", "student, non-smoker, right-handed", 1),
        (5, 65, "Non-binary", "Manchester", "over-60, non-smoker, mild-hearing-loss", 1),
        (6, 70, "Male", "Newcastle", "over-60, non-smoker, hidden-profile", 0), # Shouldn't appear in DB or website
    ]
    cursor.executemany("""
        INSERT INTO participant_profiles (user_id, age, gender, location, eligibility_tags, is_searchable)
        VALUES (?, ?, ?, ?, ?, ?);
    """, profiles)

    conn.commit()
    conn.close()
    print("Database seeded successfully at instance/recruitment.db")

if __name__ == "__main__":
    seed()
    
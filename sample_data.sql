-- ==============================================
-- Student Management System - Sample Data
-- ==============================================
-- Run this AFTER Django migrations to insert
-- test data into the database.
--
-- Usage:
--   mysql -u root -p student_management_db < sample_data.sql
-- ==============================================

-- Create the database (if it doesn't exist)
CREATE DATABASE IF NOT EXISTS student_management_db
    CHARACTER SET utf8mb4
    COLLATE utf8mb4_unicode_ci;

USE student_management_db;

-- ==============================================
-- Insert Sample Courses
-- ==============================================
INSERT INTO courses (id, course_name) VALUES
    (1, 'Computer Science'),
    (2, 'Mathematics'),
    (3, 'Physics'),
    (4, 'Electronics'),
    (5, 'Mechanical Engineering')
ON DUPLICATE KEY UPDATE course_name = VALUES(course_name);

-- ==============================================
-- Insert Sample Students
-- ==============================================
INSERT INTO students (id, name, email, course_id) VALUES
    (1, 'Rahul Sharma', 'rahul.sharma@email.com', 1),
    (2, 'Priya Patel', 'priya.patel@email.com', 1),
    (3, 'Amit Kumar', 'amit.kumar@email.com', 2),
    (4, 'Sneha Reddy', 'sneha.reddy@email.com', 3),
    (5, 'Vikram Singh', 'vikram.singh@email.com', 2),
    (6, 'Anjali Gupta', 'anjali.gupta@email.com', 4),
    (7, 'Rohit Joshi', 'rohit.joshi@email.com', 5),
    (8, 'Kavya Nair', 'kavya.nair@email.com', 1),
    (9, 'Arjun Mehta', 'arjun.mehta@email.com', 3),
    (10, 'Deepika Rao', 'deepika.rao@email.com', 4)
ON DUPLICATE KEY UPDATE name = VALUES(name);

-- ==============================================
-- Insert Sample Marks
-- ==============================================
INSERT INTO marks (id, student_id, subject, marks) VALUES
    -- Rahul's marks
    (1, 1, 'Data Structures', 85.50),
    (2, 1, 'Algorithms', 92.00),
    (3, 1, 'Database Systems', 78.75),
    -- Priya's marks
    (4, 2, 'Data Structures', 90.00),
    (5, 2, 'Algorithms', 88.50),
    (6, 2, 'Database Systems', 95.25),
    -- Amit's marks
    (7, 3, 'Calculus', 76.00),
    (8, 3, 'Linear Algebra', 82.50),
    -- Sneha's marks
    (9, 4, 'Quantum Mechanics', 91.00),
    (10, 4, 'Thermodynamics', 87.25),
    -- Vikram's marks
    (11, 5, 'Calculus', 69.50),
    (12, 5, 'Statistics', 74.00),
    -- Anjali's marks
    (13, 6, 'Circuit Theory', 88.00),
    (14, 6, 'Signals & Systems', 83.50),
    -- Rohit's marks
    (15, 7, 'Engineering Mechanics', 79.00),
    (16, 7, 'Thermodynamics', 85.50)
ON DUPLICATE KEY UPDATE marks = VALUES(marks);

-- ==============================================
-- Insert Sample Attendance
-- ==============================================
INSERT INTO attendance (id, student_id, date, status) VALUES
    -- Recent attendance records (April 2026)
    (1, 1, '2026-04-01', 'Present'),
    (2, 1, '2026-04-02', 'Present'),
    (3, 1, '2026-04-03', 'Absent'),
    (4, 2, '2026-04-01', 'Present'),
    (5, 2, '2026-04-02', 'Present'),
    (6, 2, '2026-04-03', 'Present'),
    (7, 3, '2026-04-01', 'Absent'),
    (8, 3, '2026-04-02', 'Present'),
    (9, 3, '2026-04-03', 'Present'),
    (10, 4, '2026-04-01', 'Present'),
    (11, 4, '2026-04-02', 'Absent'),
    (12, 5, '2026-04-01', 'Present'),
    (13, 5, '2026-04-02', 'Present'),
    (14, 6, '2026-04-01', 'Present'),
    (15, 6, '2026-04-02', 'Absent'),
    (16, 7, '2026-04-01', 'Absent'),
    (17, 7, '2026-04-02', 'Present'),
    (18, 8, '2026-04-01', 'Present'),
    (19, 9, '2026-04-01', 'Present'),
    (20, 10, '2026-04-01', 'Present')
ON DUPLICATE KEY UPDATE status = VALUES(status);

-- ==============================================
-- Verify inserted data
-- ==============================================
SELECT '--- Courses ---' AS '';
SELECT * FROM courses;

SELECT '--- Students ---' AS '';
SELECT s.id, s.name, s.email, c.course_name
FROM students s JOIN courses c ON s.course_id = c.id;

SELECT '--- Marks ---' AS '';
SELECT m.id, s.name AS student_name, m.subject, m.marks
FROM marks m JOIN students s ON m.student_id = s.id;

SELECT '--- Attendance ---' AS '';
SELECT a.id, s.name AS student_name, a.date, a.status
FROM attendance a JOIN students s ON a.student_id = s.id
ORDER BY a.date, s.name;

USE WorkoholicDB;
GO

IF OBJECT_ID('users', 'U') IS NOT NULL DROP TABLE users;
IF OBJECT_ID('goals', 'U') IS NOT NULL DROP TABLE goals;
IF OBJECT_ID('tasks', 'U') IS NOT NULL DROP TABLE tasks;
IF OBJECT_ID('income_entries', 'U') IS NOT NULL DROP TABLE income_entries;
IF OBJECT_ID('weight_logs', 'U') IS NOT NULL DROP TABLE weight_logs;
IF OBJECT_ID('daily_routines', 'U') IS NOT NULL DROP TABLE daily_routines;
IF OBJECT_ID('courses', 'U') IS NOT NULL DROP TABLE courses;
GO

CREATE TABLE users (
    id INT IDENTITY(1,1) PRIMARY KEY,
    full_name NVARCHAR(150) NOT NULL,
    email NVARCHAR(150) NOT NULL UNIQUE,
    password_hash NVARCHAR(255) NOT NULL,
    created_at DATETIME DEFAULT GETDATE()
);
GO

CREATE TABLE goals (
    id INT IDENTITY(1,1) PRIMARY KEY,
    user_id INT NOT NULL,
    title NVARCHAR(255) NOT NULL,
    target_date DATE NULL,
    status NVARCHAR(50) DEFAULT 'pending',
    created_at DATETIME DEFAULT GETDATE(),
    FOREIGN KEY (user_id) REFERENCES users(id)
);
GO

CREATE TABLE tasks (
    id INT IDENTITY(1,1) PRIMARY KEY,
    user_id INT NOT NULL,
    title NVARCHAR(255) NOT NULL,
    domain NVARCHAR(100) NULL,
    status NVARCHAR(50) DEFAULT 'pending',
    created_at DATETIME DEFAULT GETDATE(),
    FOREIGN KEY (user_id) REFERENCES users(id)
);
GO

CREATE TABLE income_entries (
    id INT IDENTITY(1,1) PRIMARY KEY,
    user_id INT NOT NULL,
    amount DECIMAL(10,2) NOT NULL,
    source NVARCHAR(150) NULL,
    entry_date DATE DEFAULT CAST(GETDATE() AS DATE),
    notes NVARCHAR(255) NULL,
    FOREIGN KEY (user_id) REFERENCES users(id)
);
GO

CREATE TABLE weight_logs (
    id INT IDENTITY(1,1) PRIMARY KEY,
    user_id INT NOT NULL,
    weight DECIMAL(5,2) NOT NULL,
    log_date DATE DEFAULT CAST(GETDATE() AS DATE),
    notes NVARCHAR(255) NULL,
    FOREIGN KEY (user_id) REFERENCES users(id)
);
GO

CREATE TABLE daily_routines (
    id INT IDENTITY(1,1) PRIMARY KEY,
    user_id INT NOT NULL,
    title NVARCHAR(255) NOT NULL,
    time_slot NVARCHAR(100) NULL,
    status NVARCHAR(50) DEFAULT 'pending',
    created_at DATETIME DEFAULT GETDATE(),
    FOREIGN KEY (user_id) REFERENCES users(id)
);
GO

CREATE TABLE courses (
    id INT IDENTITY(1,1) PRIMARY KEY,
    course_name NVARCHAR(150) NOT NULL,
    category NVARCHAR(100) NULL,
    description NVARCHAR(255) NULL
);
GO
CREATE DATABASE IF NOT EXISTS student_portfolio_db;
USE student_portfolio_db;

CREATE TABLE admins (
    admin_id   INT AUTO_INCREMENT PRIMARY KEY,
    username   VARCHAR(50)  NOT NULL UNIQUE,
    password   VARCHAR(256) NOT NULL
);

CREATE TABLE candidates (
    candidate_id   INT AUTO_INCREMENT PRIMARY KEY,
    name           VARCHAR(100) NOT NULL,
    roll_number    VARCHAR(20)  NOT NULL UNIQUE,
    branch         VARCHAR(50),
    year           INT,
    email          VARCHAR(100),
    phone          VARCHAR(15)
);

CREATE TABLE records (
    record_id     INT AUTO_INCREMENT PRIMARY KEY,
    candidate_id  INT NOT NULL,
    title         VARCHAR(150) NOT NULL,
    category      VARCHAR(50),
    description   TEXT,
    date_achieved DATE,
    issued_by     VARCHAR(100),
    points        INT DEFAULT 0,
    FOREIGN KEY (candidate_id) REFERENCES candidates(candidate_id) ON DELETE CASCADE
);
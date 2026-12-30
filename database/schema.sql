
USE wavenet_db;

CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(60) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    role ENUM(
        'SUPER_ADMIN',
        'ADMIN',
        'STAFF',
        'CUSTOMER'
    ) NOT NULL DEFAULT 'CUSTOMER',
    is_active BOOLEAN NOT NULL DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE customers (
    id INT AUTO_INCREMENT PRIMARY KEY,
    customer_code VARCHAR(20) NOT NULL,
    user_id INT UNIQUE,
    full_name VARCHAR(120) NOT NULL,
    email VARCHAR(160) UNIQUE,
    phone VARCHAR(30) NOT NULL,
    service_address VARCHAR(255) NOT NULL,
    status ENUM(
        'ACTIVE',
        'INACTIVE',
        'SUSPENDED'
    ) NOT NULL DEFAULT 'ACTIVE',

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id)
);

CREATE TABLE plans (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(80) NOT NULL UNIQUE,
    download_mbps DECIMAL(8,2) NOT NULL,
    upload_mbps DECIMAL (8,2) NOT NULL,
    monthly_price DECIMAL (10,2) NOT NULL,
    data_cap_gb DECIMAL(10,2),
    is_active BOOLEAN DEFAULT TRUE,
    CHECK (download_mbps > 0),
    CHECK (upload_mbps > 0),
    CHECK (monthly_price >= 0)
);

CREATE TABLE subscriptions (
    id INT AUTO_INCREMENT PRIMARY KEY,
    customer_id INT NOT NULL,
    plan_id INT NOT NULL,
    start_date DATE NOT NULL,
    end_date DATE NOT NULL,
    status ENUM(
        'ACTIVE',
        'EXPIRED',
        'SUSPENDED',
        'CANCELLED'
    ) DEFAULT 'ACTIVE',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (customer_id) REFERENCES customers(id),
    FOREIGN KEY (plan_id) REFERENCES plans(id),
    INDEX idx_subscription_customer(customer_id),
    INDEX idx_subscription_status(status)
);

CREATE TABLE payments (
    id INT AUTO_INCREMENT PRIMARY KEY,
    customer_id INT NOT NULL,
    subscription_id INT,
    reference VARCHAR(80) NOT NULL UNIQUE,
    amount DECIMAL(10,2) NOT NULL,
    method ENUM(
        'SIMULATED_MPESA',
        'CASH',
        'BANK'
    ) NOT NULL,
    status ENUM(
        'PENDING',
        'SUCCESS',
        'FAILED'
    ) DEFAULT 'PENDING',
    paid_at DATETIME,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (customer_id) REFERENCES customers(id),
    FOREIGN KEY (subscription_id) REFERENCES subscriptions(id),
    CHECK (amount > 0)
);

CREATE TABLE routers (
    id INT AUTO_INCREMENT PRIMARY KEY,
    router_name VARCHAR(100) NOT NULL UNIQUE,
    site VARCHAR(160) NOT NULL,
    management_ip VARCHAR(45),
    status ENUM(
        'ONLINE',
        'OFFLINE',
        'MAINTENANCE'
    ) DEFAULT 'OFFLINE',
    last_seen DATETIME
);

CREATE TABLE network_events (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    router_id INT NOT NULL,
    event_type ENUM(
        'STATUS_CHANGE',
        'OUTAGE',
        'RECOVERY',
        'SIMULATED_TRAFFIC'
    ) NOT NULL,
    details VARCHAR(500) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (router_id) REFERENCES routers(id)
);

CREATE TABLE connection_sessions (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    customer_id INT NOT NULL,
    router_id INT NOT NULL,
    ip_address VARCHAR(45),
    started_at DATETIME NOT NULL,
    ended_at DATETIME,
    upload_mb DECIMAL(12,2) DEFAULT 0,
    download_mb DECIMAL(12,2) DEFAULT 0,
    status ENUM('ACTIVE', 'CLOSED') DEFAULT 'ACTIVE',
    FOREIGN KEY (customer_id) REFERENCES customers(id),
    FOREIGN KEY (router_id) REFERENCES routers(id)
);

CREATE TABLE notifications (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    customer_id INT,
    title VARCHAR(150) NOT NULL,
    message VARCHAR(500) NOT NULL,
    is_read BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (customer_id) REFERENCES customers(id)
);

CREATE TABLE audit_logs (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    user_id INT,
    action VARCHAR(120) NOT NULL,
    details TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id)
);
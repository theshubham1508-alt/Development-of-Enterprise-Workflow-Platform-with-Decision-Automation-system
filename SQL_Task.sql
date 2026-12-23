CREATE TABLE agent_tasks (
    task_id VARCHAR(32) PRIMARY KEY,
    user_request TEXT NOT NULL,
    agent_name VARCHAR(50) NOT NULL, -- analysis_agent | decision_agent
    status VARCHAR(20) NOT NULL,     -- completed | partial | failed
    next_agent VARCHAR(50),
    error_code VARCHAR(50),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE analysis_metrics (
    task_id VARCHAR(32) PRIMARY KEY,
    previous_sales DECIMAL(12, 2),
    current_sales DECIMAL(12, 2),
    sales_change_pct DECIMAL(6, 2),
    customer_complaints INT,
    customer_satisfaction DECIMAL(5, 2),
    analysis_summary TEXT,
    FOREIGN KEY (task_id) REFERENCES agent_tasks(task_id)
);

CREATE TABLE decision_options (
    option_id INT PRIMARY KEY,
    task_id VARCHAR(32) NOT NULL,
    option_name VARCHAR(120) NOT NULL,
    cost DECIMAL(10, 2) NOT NULL,
    benefit DECIMAL(10, 2) NOT NULL,
    risk DECIMAL(10, 2) DEFAULT 0,
    weighted_score DECIMAL(10, 2),
    is_recommended BOOLEAN DEFAULT FALSE,
    FOREIGN KEY (task_id) REFERENCES agent_tasks(task_id)
);

INSERT INTO agent_tasks VALUES
('TASK001', 'Analyze monthly business performance', 'analysis_agent', 'completed', 'decision_agent', NULL, CURRENT_TIMESTAMP),
('TASK002', 'Evaluate business improvement options', 'decision_agent', 'completed', NULL, NULL, CURRENT_TIMESTAMP);

INSERT INTO analysis_metrics VALUES
('TASK001', 50000.00, 40000.00, -20.00, 25, 65.00, 'Sales decreased by 20%; high complaints (>20); CSAT <70%.');

INSERT INTO decision_options VALUES
(1, 'TASK002', 'Improve Marketing', 10, 25, 5, NULL, FALSE),
(2, 'TASK002', 'Improve Customer Service', 8, 30, 3, NULL, TRUE),
(3, 'TASK002', 'Offer Discounts', 15, 20, 8, NULL, FALSE);

-- Recommended option per task
SELECT task_id, option_name, cost, benefit, risk
FROM decision_options
WHERE is_recommended = TRUE;

-- Failed or partial agent executions
SELECT task_id, agent_name, status, error_code
FROM agent_tasks
WHERE status <> 'completed';

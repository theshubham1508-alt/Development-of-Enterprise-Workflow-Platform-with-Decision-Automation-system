-- SQL Task - Enterprise Workflow Platform with Decision Automation System
-- Intern: Shubham Kumar (theshubham1508-alt)

-- 1. Create Tables
CREATE TABLE agents (
    agent_id INT PRIMARY KEY,
    agent_name VARCHAR(100) NOT NULL,
    module_code VARCHAR(10) NOT NULL,
    role_description VARCHAR(255)
);

CREATE TABLE workflows (
    workflow_id INT PRIMARY KEY,
    workflow_name VARCHAR(150) NOT NULL,
    priority VARCHAR(20) CHECK (priority IN ('High', 'Medium', 'Low')),
    status VARCHAR(30) DEFAULT 'Pending',
    assigned_agent_id INT,
    execution_time_sec DECIMAL(10, 2),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (assigned_agent_id) REFERENCES agents(agent_id)
);

-- 2. Insert Sample Data
INSERT INTO agents (agent_id, agent_name, module_code, role_description) VALUES
(1, 'Planning & Research Agent', 'M4', 'Breaks down requests and gathers context'),
(2, 'Analysis Agent', 'M5', 'Analyzes structured and unstructured data'),
(3, 'Decision Agent', 'M5', 'Evaluates options and recommends final actions'),
(4, 'Memory Agent', 'M6', 'Maintains short-term and long-term workflow memory');

INSERT INTO workflows (workflow_id, workflow_name, priority, status, assigned_agent_id, execution_time_sec) VALUES
(101, 'Invoice Approval Automation', 'High', 'Completed', 3, 12.40),
(102, 'Customer Churn Risk Analysis', 'High', 'Completed', 2, 18.75),
(103, 'Weekly Operations Summary', 'Medium', 'In Progress', 2, 9.20),
(104, 'Vendor Policy Lookup', 'Low', 'Pending', 1, 5.10),
(105, 'Loan Eligibility Decision', 'High', 'Completed', 3, 14.30);

-- 3. Analytical Queries
-- Query A: Count workflows by status
SELECT status, COUNT(*) AS total_workflows
FROM workflows
GROUP BY status;

-- Query B: Average execution time per agent
SELECT a.agent_name, a.module_code, ROUND(AVG(w.execution_time_sec), 2) AS avg_exec_time_sec
FROM agents a
LEFT JOIN workflows w ON a.agent_id = w.assigned_agent_id
GROUP BY a.agent_name, a.module_code
ORDER BY avg_exec_time_sec DESC;

-- Query C: High-priority completed workflows
SELECT workflow_id, workflow_name, execution_time_sec
FROM workflows
WHERE priority = 'High' AND status = 'Completed'
ORDER BY execution_time_sec ASC;

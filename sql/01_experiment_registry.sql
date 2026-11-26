-- 实验登记与决策表（示例）
SELECT experiment_id, quarter, team, cycle_days, p_value, decision
FROM experiment_registry
WHERE quarter = '2025Q3'
ORDER BY cycle_days;

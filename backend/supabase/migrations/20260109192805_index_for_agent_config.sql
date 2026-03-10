CREATE INDEX CONCURRENTLY IF NOT EXISTS idx_agents_account_reqaly_default 
    ON agents(account_id) 
    WHERE metadata->>'is_reqaly_default' = 'true';
-- Normalize audit.AuditType column to VARCHAR(10) to accept codes like 'A' or 'AI'
ALTER TABLE audit MODIFY COLUMN AuditType VARCHAR(10) NOT NULL DEFAULT 'R';

-- Optional: backfill numeric codes (1/2/3/4/5) to letters if present
UPDATE audit SET AuditType = 'I' WHERE AuditType = '1';
UPDATE audit SET AuditType = 'E' WHERE AuditType = '2';
UPDATE audit SET AuditType = 'S' WHERE AuditType = '3';
UPDATE audit SET AuditType = 'A' WHERE AuditType = '4';
UPDATE audit SET AuditType = 'R' WHERE AuditType = '5';


-- Fix RBAC permissions for policy approval
-- This script grants approve_policy permission to users with appropriate roles

-- Grant approve_policy permission to GRC Administrators
UPDATE rbac 
SET ApprovePolicy = 1 
WHERE Role = 'GRC Administrator' 
  AND IsActive = 'Y' 
  AND ApprovePolicy = 0;

-- Grant approve_policy permission to Policy Managers
UPDATE rbac 
SET ApprovePolicy = 1 
WHERE Role = 'Policy Manager' 
  AND IsActive = 'Y' 
  AND ApprovePolicy = 0;

-- Grant approve_policy permission to Policy Approvers
UPDATE rbac 
SET ApprovePolicy = 1 
WHERE Role = 'Policy Approver' 
  AND IsActive = 'Y' 
  AND ApprovePolicy = 0;

-- Grant approve_policy permission to Compliance Managers
UPDATE rbac 
SET ApprovePolicy = 1 
WHERE Role = 'Compliance Manager' 
  AND IsActive = 'Y' 
  AND ApprovePolicy = 0;

-- Grant approve_policy permission to Compliance Approvers
UPDATE rbac 
SET ApprovePolicy = 1 
WHERE Role = 'Compliance Approver' 
  AND IsActive = 'Y' 
  AND ApprovePolicy = 0;

-- Grant approve_policy permission to Executive/Senior Management
UPDATE rbac 
SET ApprovePolicy = 1 
WHERE Role = 'Executive/Senior Management' 
  AND IsActive = 'Y' 
  AND ApprovePolicy = 0;

-- Show the updated permissions
SELECT 
    username,
    role,
    ApprovePolicy as approve_policy,
    ViewAllPolicy as view_all_policy,
    EditPolicy as edit_policy,
    CreatePolicy as create_policy
FROM rbac 
WHERE IsActive = 'Y' 
ORDER BY role, username;

-- Show specific user permissions (replace 'vikram.patel' with actual username if different)
SELECT 
    username,
    role,
    ApprovePolicy as approve_policy,
    ViewAllPolicy as view_all_policy,
    EditPolicy as edit_policy,
    CreatePolicy as create_policy
FROM rbac 
WHERE username LIKE '%vikram%' 
  AND IsActive = 'Y';

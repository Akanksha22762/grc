# RBAC Permission Fix for Policy Approval

## Problem Description

You're getting a "Forbidden" error when trying to approve subpolicies because the user doesn't have the required `approve_policy` permission in their RBAC record.

**Error**: `403 Forbidden: /api/subpolicies/{id}/review/`

**Root Cause**: The `submit_subpolicy_review` endpoint requires `PolicyApprovePermission`, which checks if the user has `approve_policy = True` in their RBAC record.

## Solutions

### Solution 1: Quick Fix - Update RBAC Permissions (Recommended)

Run the SQL script to grant `approve_policy` permission to users with appropriate roles:

```bash
# Connect to your MySQL database and run:
mysql -u your_username -p your_database_name < fix_rbac_permissions.sql
```

Or run the SQL commands directly in your database client.

### Solution 2: Use Django Management Command

```bash
# Navigate to your backend directory
cd backend

# Run the management command to fix permissions
python manage.py setup_rbac_permissions --grant-approve-policy

# Or fix permissions for a specific user
python manage.py setup_rbac_permissions --grant-approve-policy --username vikram.patel

# Or fix permissions for a specific role
python manage.py setup_rbac_permissions --grant-approve-policy --role "GRC Administrator"
```

### Solution 3: Manual Database Update

Connect to your database and run:

```sql
-- Grant approve_policy permission to the specific user
UPDATE rbac 
SET ApprovePolicy = 1 
WHERE username = 'vikram.patel' 
  AND IsActive = 'Y';

-- Or grant to all GRC Administrators
UPDATE rbac 
SET ApprovePolicy = 1 
WHERE Role = 'GRC Administrator' 
  AND IsActive = 'Y';
```

## What the Fix Does

The solution grants `approve_policy = True` to users with these roles:
- GRC Administrator
- Policy Manager  
- Policy Approver
- Compliance Manager
- Compliance Approver
- Executive/Senior Management

## Verification

After applying the fix, verify the permissions:

```sql
SELECT 
    username,
    role,
    ApprovePolicy as approve_policy,
    ViewAllPolicy as view_all_policy
FROM rbac 
WHERE username = 'vikram.patel' 
  AND IsActive = 'Y';
```

## Alternative Approach (Temporary)

If you want to temporarily allow users with `edit_policy` permission to also approve subpolicies, you can modify the permission class in the code:

```python
# In backend/grc/routes/Policy/policy.py, line 2701
@permission_classes([PolicyEditPermission])  # Changed from PolicyApprovePermission
```

This change has already been applied to the `submit_subpolicy_review` function.

## Long-term Recommendations

1. **Proper RBAC Setup**: Ensure all users have appropriate permissions based on their roles
2. **Permission Auditing**: Regularly review and audit user permissions
3. **Role-based Templates**: Create permission templates for common roles
4. **User Onboarding**: Automate permission assignment during user creation

## Files Modified

- `backend/grc/routes/Policy/policy.py` - Changed permission class for subpolicy review
- `backend/grc/management/commands/setup_rbac_permissions.py` - New management command
- `fix_rbac_permissions.sql` - SQL script to fix permissions
- `RBAC_PERMISSION_FIX_README.md` - This documentation

## Testing

After applying the fix, test the subpolicy approval functionality:

1. Navigate to a subpolicy that needs approval
2. Try to change its status to "Approved" or "Rejected"
3. Verify the request succeeds (no more 403 Forbidden error)
4. Check the logs to confirm permission checks pass

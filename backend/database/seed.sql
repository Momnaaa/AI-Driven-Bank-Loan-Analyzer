INSERT INTO roles (name, description)
VALUES
(
    'Administrator',
    'Manages staff accounts, roles and permissions'
),
(
    'Loan Officer',
    'Reviews loan applications and applicant documents'
)
ON CONFLICT (name) DO NOTHING;


INSERT INTO permissions (name, code, description)
VALUES
(
    'View Loan Applications',
    'view_loan_applications',
    'View submitted loan applications'
),
(
    'Review Documents',
    'review_documents',
    'Review applicant and guarantor documents'
),
(
    'Update Loan Status',
    'update_loan_status',
    'Update loan application status'
),
(
    'Manage Staff',
    'manage_staff',
    'Create, update and manage staff accounts'
),
(
    'Manage Roles',
    'manage_roles',
    'Assign roles and manage permissions'
),
(
    'View Reports',
    'view_reports',
    'View loan analysis and reports'
)
ON CONFLICT (code) DO NOTHING;


INSERT INTO role_permissions (role_id, permission_id)
SELECT r.id, p.id
FROM roles r
CROSS JOIN permissions p
WHERE
    r.name = 'Administrator'
    OR (
        r.name = 'Loan Officer'
        AND p.code IN (
            'view_loan_applications',
            'review_documents',
            'update_loan_status',
            'view_reports'
        )
    )
ON CONFLICT (role_id, permission_id) DO NOTHING;
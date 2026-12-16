
## 1. Roles Table

**Purpose:** Stores the roles that can be assigned to bank staff members.

| Column | Data Type | Constraints | Description |
|---|---|---|---|
| id | BIGSERIAL | Primary Key | Unique ID for each role |
| name | VARCHAR(50) | NOT NULL, UNIQUE | Name of the role |
| description | TEXT | NULL allowed | Details about the role |
| created_at | TIMESTAMPTZ | NOT NULL, DEFAULT NOW() | Date and time when the role was created |

### Initial Roles

- Administrator
- Loan Officer


## 2. Permissions Table

**Purpose:** Stores all permissions available in the bank staff web system.

| Column | Data Type | Constraints | Description |
|---|---|---|---|
| id | BIGSERIAL | Primary Key | Unique ID for each permission |
| name | VARCHAR(100) | NOT NULL, UNIQUE | Name of the permission |
| code | VARCHAR(100) | NOT NULL, UNIQUE | Unique code used by the backend |
| description | TEXT | NULL allowed | Details about the permission |
| created_at | TIMESTAMPTZ | NOT NULL, DEFAULT NOW() | Date and time when the permission was created |


## 3. Role Permissions Table

**Purpose:** Connects roles with their assigned permissions.

| Column | Data Type | Constraints | Description |
|---|---|---|---|
| role_id | BIGINT | Primary Key, Foreign Key | References roles(id) |
| permission_id | BIGINT | Primary Key, Foreign Key | References permissions(id) |
| created_at | TIMESTAMPTZ | NOT NULL, DEFAULT NOW() | Date and time when the permission was assigned |

### Relationships

- role_id references roles(id).
- permission_id references permissions(id).
- Both columns together form a composite primary key.
- A role can have multiple permissions.
- A permission can be assigned to multiple roles.


## 4. Users Table

**Purpose:** Stores bank staff account information and login security details.

| Column | Data Type | Constraints | Description |
|---|---|---|---|
| id | BIGSERIAL | Primary Key | Unique ID for each staff member |
| role_id | BIGINT | NOT NULL, Foreign Key | References roles(id) |
| full_name | VARCHAR(100) | NOT NULL | Full name of the staff member |
| email | VARCHAR(255) | NOT NULL, UNIQUE | Email used for login |
| password_hash | VARCHAR(255) | NOT NULL | Securely hashed password |
| is_active | BOOLEAN | NOT NULL, DEFAULT TRUE | Indicates whether the account is active |
| failed_login_attempts | INTEGER | NOT NULL, DEFAULT 0, CHECK (failed_login_attempts >= 0) | Number of consecutive failed login attempts |
| locked_until | TIMESTAMPTZ | NULL allowed | Time until which the account remains locked |
| created_at | TIMESTAMPTZ | NOT NULL, DEFAULT NOW() | Account creation date and time |
| updated_at | TIMESTAMPTZ | NOT NULL, DEFAULT NOW() | Last account update date and time |

### Relationships

- role_id references roles(id).
- Each staff member has exactly one role.
- One role can be assigned to many staff members.

### Login Security Rules

- After 5 consecutive failed login attempts, the account is locked for 15 minutes.
- After a successful login, failed_login_attempts resets to 0.
- Deactivated accounts cannot log in.
- Passwords are stored as hashes, never as plain text.


## 5. Sessions Table

**Purpose:** Stores login sessions for bank staff members and manages session security.

| Column | Data Type | Constraints | Description |
|---|---|---|---|
| id | BIGSERIAL | Primary Key | Unique ID for each session |
| user_id | BIGINT | NOT NULL, Foreign Key | References users(id) |
| token_hash | VARCHAR(255) | NOT NULL, UNIQUE | Hashed session token |
| expires_at | TIMESTAMPTZ | NOT NULL | Date and time when the session expires |
| revoked_at | TIMESTAMPTZ | NULL allowed | Date and time when the session was logged out or revoked |
| created_at | TIMESTAMPTZ | NOT NULL, DEFAULT NOW() | Session creation date and time |

### Relationships

- user_id references users(id).
- One staff member can have multiple sessions.
- Each session belongs to one staff member.

### Session Security Rules

- A new session is created after successful login.
- Session tokens are stored as hashes, not plain text.
- During logout, revoked_at is updated.
- Expired or revoked sessions cannot be reused.
- When an account is deactivated, its active sessions should also be revoked.


## 6. Overall Database Relationships

1. **Roles → Users:** One role can be assigned to many users, but each user has exactly one role.
2. **Roles → Role Permissions:** One role can have multiple permissions.
3. **Permissions → Role Permissions:** One permission can be assigned to multiple roles.
4. **Users → Sessions:** One user can have multiple login sessions.

### Entity Relationship Diagram

```mermaid
erDiagram
    ROLES ||--o{ USERS : assigned_to
    ROLES ||--o{ ROLE_PERMISSIONS : has
    PERMISSIONS ||--o{ ROLE_PERMISSIONS : assigned
    USERS ||--o{ SESSIONS : creates

    ROLES {
        bigint id PK
        varchar name
        text description
    }

    USERS {
        bigint id PK
        bigint role_id FK
        varchar full_name
        varchar email
        varchar password_hash
        boolean is_active
        integer failed_login_attempts
        timestamptz locked_until
    }

    PERMISSIONS {
        bigint id PK
        varchar name
        varchar code
        text description
    }

    ROLE_PERMISSIONS {
        bigint role_id PK, FK
        bigint permission_id PK, FK
        timestamptz created_at
    }

    SESSIONS {
        bigint id PK
        bigint user_id FK
        varchar token_hash
        timestamptz expires_at
        timestamptz revoked_at
    }
```


## 7. Additional Database Constraints and Indexes

### Constraints

1. Each staff member must have one valid role.
2. Email addresses must be unique.
3. Permission names and codes must be unique.
4. A role cannot have the same permission assigned twice.
5. A session token hash must be unique.
6. Failed login attempts cannot be negative.
7. Foreign keys must reference existing records.
8. A database trigger named trg_users_updated_at runs before every update on the users table.
9. It automatically updates updated_at using clock_timestamp().

### Recommended Indexes

| Table | Column | Purpose |
|---|---|---|
| users | role_id | Faster role-based user searches |
| sessions | user_id | Faster session searches |
| sessions | expires_at | Faster expired-session checks |
| role_permissions | permission_id | Faster permission searches |

### Important Security Notes

- Store passwords using Argon2id or bcrypt hashing.
- Store only hashed session tokens.
- Normalize email addresses to lowercase before storing and checking them.
- Validate permissions in the FastAPI backend, not only in the React frontend.
- When a staff account is deactivated, revoke its active sessions.
- Update updated_at whenever a user record changes.


## 8. Additional Database Rules

1. A role cannot be deleted if staff members are assigned to it.
2. Deleting a role also deletes its related records from the role_permissions table.
3. Deleting a permission also deletes its role-permission records.
4. Permanently deleting a user also deletes their sessions.
5. Deactivating a user does not delete their account. Their active sessions are revoked.
6. After the 15-minute login lock expires, the failed login counter is reset.
7. The updated_at field changes automatically whenever a user record is updated.

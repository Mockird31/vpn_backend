```mermaid
erDiagram
    user {
        BIGINT id PK
        TEXT username 
        BIGINT telegram_id 
        TIMESTAMP created_at
        TIMESTAMP updated_at
    }

    protocol {
        BIGINT id PK
        TEXT protocol
        BIGINT num_of_devices
        BIGINT admin_id FK
        TIMESTAMP created_at
        TIMESTAMP updated_at
    }

    subscription {
        BIGINT id PK
        BIGINT cost
        BIGINT user_id FK
        TIMESTAMP start
        TIMESTAMP end
    }
    user ||--|| protocol : "has"
    user ||--|| subscription : "has"
```
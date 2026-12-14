# Odin Skill — designing the data model (ERD)

Used by SKILL.md §2–§3 (phase 3 in §0b) and by every step that changes stored data. Result: `design/10.data_model.md`; template in [templates.md](templates.md).

## 1. What an ERD is

An **Entity Relationship Diagram** shows **what data is stored** and **how the pieces relate**. It is derived from the features in the PRD (`07`).

- Written by: the back-end developer, analyst or database engineer, or the AI.
- Checked by: the team; the user confirms the business rules in plain words ("one customer can have many orders, right?").
- Why it matters: the database is the hardest part to change once real data exists. A screen can be redrawn in an hour; a wrong relation can force a data migration and a rewrite of many queries.

## 2. Parts

- **Entity**: a thing or concept that is stored; becomes a **table** (customers, products, orders).
- **Attribute**: becomes a **column**, with a type and constraints:
  - **PK** primary key: unique ID of a row.
  - **FK** foreign key: points to a row in another table.
  - **UK** unique: no two rows may share the value (e.g. e-mail).
  - NOT NULL (required) and default values.
- **Relationship**: a line between two entities, with a name ("places", "contains") and a **cardinality**.

## 3. Cardinality

| Kind | Meaning | Example | How it is built |
|---|---|---|---|
| 1:1 | one to one | order – payment | FK with a unique constraint on one side |
| 1:N | one to many | customer – orders | FK on the "many" side (`orders.customer_id`) |
| M:N | many to many | orders – products | a linking table (`order_items`) with two FKs |

Find it by asking in **both directions**: "How many orders can one customer have?" and "How many customers can one order belong to?"

**Crow's foot notation** (used by Mermaid and dbdiagram.io), read at each end of the line:
- `||` exactly one
- `o|` zero or one
- `|{` one or many
- `o{` zero or many

## 4. Three levels

| Level | Contains | Where in odin-skill |
|---|---|---|
| Conceptual | Entities and relations only | Design proposal (SKILL.md §2), to agree the business rules with the user |
| Logical | + attributes, PK/FK, M:N split into linking tables | `10.data_model.md` written in §3 |
| Physical | + exact types for the chosen database (`VARCHAR(100)`, `DECIMAL(12,2)`), indexes, constraints | `10` and the migration files, during implementation |

## 5. From PRD to ERD in ten steps

1. **Mark the nouns** in the user stories and acceptance criteria of `07`: they are candidate entities (customer, product, cart, order, payment, tracking number).
2. **Filter them.** Keep as a table what must be stored for later; turn the rest into attributes. Example: the tracking number becomes a column of `orders`; for an MVP the cart can live in the browser.
3. **List the attributes** from the acceptance criteria (stock, status, shipping cost, tracking number).
4. **Give every table a PK.**
5. **Set each relation and its cardinality**, asking in both directions (§3).
6. **Split every M:N** into a linking table.
7. **Normalise to third normal form (3NF):** no data copied around (the customer's name is not repeated in every order), and every column depends on the key of its own table. Break this rule only on purpose, and write down why (see "snapshot" in §7).
8. **Add the technical detail:** types, constraints, indexes for frequent searches, `created_at` and `updated_at`.
9. **Check against the PRD:** walk through every F-ID and confirm its data can be stored and read back. Fill the feature coverage table in `10`.
10. **Review** with the team (and the conceptual level with the user), then write the first migration.

## 6. Example: online store (from the PRD example in [prd.md](prd.md) §11)

```mermaid
erDiagram
    customers ||--o{ orders : places
    orders ||--|{ order_items : contains
    products ||--o{ order_items : "is ordered in"
    orders ||--o| payments : "is paid by"

    customers {
        int id PK
        string name
        string email UK
        string password_hash
        string phone
        datetime created_at
    }
    products {
        int id PK
        string name
        text description
        decimal price
        int stock
        string photo_url
        boolean active
        datetime created_at
    }
    orders {
        int id PK
        int customer_id FK
        string status "awaiting_payment, paid, shipped, done"
        text shipping_address
        decimal shipping_cost
        decimal total
        string tracking_no
        datetime created_at
    }
    order_items {
        int id PK
        int order_id FK
        int product_id FK
        int quantity
        decimal unit_price
    }
    payments {
        int id PK
        int order_id FK
        string method
        string status
        decimal amount
        string gateway_ref
        datetime paid_at
    }
```

Paste it into mermaid.live to see the picture.

Feature coverage:

| F-ID | Tables / columns |
|---|---|
| F1 Catalog | `products.stock`, `products.active` |
| F2 Checkout | `orders`, `order_items`, `orders.shipping_cost`, `orders.total` |
| F3 Payment | `payments`, `orders.status` |
| F4 Tracking | `orders.status`, `orders.tracking_no` |
| F5 Account | `customers` |
| F6 Manage products | `products` |
| F7 Manage orders | `orders`, `products.stock` |

## 7. Rules of thumb

- **Snapshot what can change later.** Store `unit_price` in `order_items` and `shipping_address` in `orders`: prices and addresses change, but an old order must keep what was true when it was placed.
- **Do not delete business records.** Use a status or an `active` flag (soft delete).
- **Money is `DECIMAL`, never `FLOAT`**, which rounds unpredictably.
- **Never store passwords**, only a hash made by a password-hashing function (bcrypt, argon2).
- **Name consistently:** snake_case; plural or singular table names, but one choice for the whole project (plural also avoids reserved words such as `order`).
- **Every FK gets an index**; so does every column that is searched or filtered often.
- **Status columns list their allowed values** in `10` (and in a check constraint or enum where the database supports it).

## 8. Changing the data model later

- Change the schema only through **migration files**, one per step, named after the step ID, and say in each how it is rolled back.
- Test each migration on a copy with realistic data. Take a backup before running it on production.
- Never change a production schema by hand.
- Destructive changes (dropping a column or table, changing a type) are a "stop and ask" (SKILL.md §5). Do them in two releases: first stop using the column, then remove it.
- Update `10` in the same step (stage 6, Record), including its migration table.
- If the change comes from a new or changed feature, it is a change request: `07` first (SKILL.md §6).

## 9. Projects without a database

Files, JSON, configuration, messages between devices are data too. Describe each format as an entity: fields, types, required or optional, version number. Add an invariant to `01` such as "older files keep loading; new fields only add".

## 10. Adopt mode (existing code)

Build the physical ERD from what exists: schema dump, migration files, ORM models. The code is right (SKILL.md §7 rule 2). Write the questions you could not answer from the code (meaning of a column, unused tables) under "Decisions needed" in `03`.

## 11. Tools

- **Mermaid** (preferred): text in `10`, diffable in git, rendered by GitHub and most editors.
- dbdiagram.io, draw.io, MySQL Workbench, pgAdmin, or a generator from the live database: fine for drawing, but paste the result (or its text source) into `10`.

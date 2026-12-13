**Course:** INSY 8311 — Database Development with PL/SQL  
**Institution:** Adventist University of Central Africa (AUCA)  
**Student Name:** Abdelgafar Faisal  
**Student ID:** 28874  
**Group:** D  
**GitHub Repository:** [moreaboutfaisal/abdelgafar_28874_chessArena](https://github.com/moreaboutfaisal/abdelgafar_28874_chessArena)

---

## Project Overview

**ChessArena Rwanda** is a centralized relational database and web application designed to automate chess tournament operations, player rating calculations, and anti-cheating monitoring across Rwandan chess clubs and national events. The system replaces manual spreadsheet tracking with an Oracle Database 21c backend driven by PL/SQL business logic and a Python/Streamlit analytical interface.

### Core Objectives
- **Automated Swiss Pairing:** Pair players across tournament rounds without repeat matchups while balancing colors and score groups.
- **Dynamic Elo Rating Engine:** Compute and update player ratings immediately after verified match results using standard FIDE-inspired K-factor rules.
- **Result Verification & Standings:** Maintain real-time tournament leaderboards, tie-breaks, and match histories.
- **Fair-Play & Anomaly Monitoring:** Flag suspicious win streaks, rapid rating spikes, and irregular game outcomes for arbiter review.

---

## System Architecture & Technology Stack

- **Database Engine:** Oracle Database 21c Enterprise/Express Edition (Pluggable Database Architecture)
- **Backend Logic:** SQL & PL/SQL (Stored Procedures, Functions, Triggers, Packages, Cursors, and Audit Logs)
- **Process & Data Modeling:** BPMN 2.0 (Camunda Modeler / BPMN.io) & Entity-Relationship Modeling (BCNF Normalized)
- **Frontend & Analytics Dashboard:** Python & Streamlit
- **Version Control:** Git & GitHub Desktop

---

## Phase I: Problem Identification & Project Proposal

### 1. Problem Statement
Chess tournaments in local clubs and national events often rely on manual spreadsheets or disconnected tools for pairings, Elo rating calculations, and fair-play checks, leading to pairing errors, delayed standings, and unmonitored rating anomalies.

### 2. Proposed Solution & Scope
- Centralize player profiles, tournament registrations, rounds, matches, rating audits, and fair-play alerts in Oracle Database 21c.
- Enforce business rules directly inside the database layer using PL/SQL procedures, functions, packages, and triggers.
- Provide an interactive Streamlit interface for tournament organizers and arbiters.

---

## Phase II: Business Process Modeling (BPMN) & Relational Data Design

### 1. Business Process Model (BPMN 2.0)
The end-to-end tournament workflow modeled in BPMN covers:
1. **Player Registration & Validation:** Verifying player eligibility, federation ID, and active status before tournament entry.
2. **Round Generation & Swiss Pairing:** Automatically matching players per round based on current points, color balance, and prior opponents.
3. **Match Execution & Result Submission:** Recording game results (`1-0`, `0-1`, `0.5-0.5`, or forfeit) by arbiters.
4. **Automated Elo Rating Calculation:** Recalculating both players' ratings immediately upon match verification and recording audit entries.
5. **Fair-Play Review & Escalation:** Automatically flagging abnormal performance spikes or win streaks for arbiter investigation before finalizing standings.

### 2. Entity-Relationship Model & Normalization (BCNF)
The database schema is normalized to **Boyce-Codd Normal Form (BCNF)** to eliminate update, insertion, and deletion anomalies across **7 core relational tables**:

| # | Table Name | Primary Key | Foreign Keys | Description & Role |
| :- | :--- | :--- | :--- | :--- |
| 1 | **`PLAYERS`** | `player_id` | — | Stores player personal details, federation code, current Elo rating, title, and account status |
| 2 | **`TOURNAMENTS`** | `tournament_id` | — | Defines tournament name, location, format (Swiss/Round-Robin), time control, start/end dates, and status |
| 3 | **`REGISTRATIONS`** | `registration_id` | `player_id`, `tournament_id` | Tracks player enrollment per tournament, initial seed rating, and active/withdrawn status |
| 4 | **`ROUNDS`** | `round_id` | `tournament_id` | Represents each tournament round, round number, start/end timestamps, and completion state |
| 5 | **`MATCHES`** | `match_id` | `round_id`, `white_player_id`, `black_player_id` | Records board pairings, piece colors, match outcome, points awarded, and PGN reference |
| 6 | **`RATING_HISTORY`** | `history_id` | `player_id`, `match_id` | Full audit trail of every Elo change (`old_rating`, `new_rating`, `rating_delta`, `changed_at`) |
| 7 | **`FAIR_PLAY_ALERTS`** | `alert_id` | `player_id`, `match_id` | Logs integrity flags, anomaly type, severity level, arbiter review notes, and resolution status |

### 3. Planned PL/SQL Business Logic Components

| Component Type | Object Name | Purpose |
| :--- | :--- | :--- |
| **Package** | `PKG_CHESS_TOURNAMENT` | Encapsulates round generation, Swiss pairing validation, and tournament state transitions |
| **Procedure** | `PRC_RECORD_MATCH_RESULT` | Validates match scores, updates standings, and triggers rating recalculation |
| **Function** | `FN_CALCULATE_ELO_DELTA` | Computes expected score and Elo rating adjustment based on opponent rating and K-factor |
| **Trigger** | `TRG_AUDIT_RATING_AND_FAIRPLAY` | Logs rating changes to `RATING_HISTORY` and raises alerts in `FAIR_PLAY_ALERTS` on anomalies |

---

## Phase III: Pluggable Database (PDB), Storage & Verification

### 1. PDB & Storage Configuration
- **Pluggable Database (PDB):** `d_28874_abdelgafar_chess_db` (`CON_ID: 5`, Open Mode: `READ WRITE`)
- **PDB Administrator:** `abdelgafar_admin`
- **Archive Log Mode:** `ARCHIVELOG` (Enabled at CDB level for recovery and auditability)
- **Configured Tablespaces:**
  - `CHESS_DATA` (`100 MB`, `AUTOEXTEND ON NEXT 10M MAXSIZE 1G`) — Default permanent tablespace
  - `CHESS_IDX` (`50 MB`, `AUTOEXTEND ON NEXT 10M MAXSIZE 500M`) — Dedicated index tablespace
  - `CHESS_TEMP` (`50 MB`, `AUTOEXTEND ON NEXT 10M MAXSIZE 500M`) — Temporary sort/join tablespace

### 2. Database Setup Scripts (`database/setup/`)
- [`01_create_pdb.sql`](database/setup/01_create_pdb.sql) — Creates, opens, and saves the state of `d_28874_abdelgafar_chess_db`
- [`02_create_user.sql`](database/setup/02_create_user.sql) — Configures `abdelgafar_admin` and grants `DBA` and `CREATE SESSION` privileges
- [`03_tablespaces.sql`](database/setup/03_tablespaces.sql) — Creates `CHESS_DATA`, `CHESS_IDX`, and `CHESS_TEMP` and assigns user quotas
- [`04_archive_log.sql`](database/setup/04_archive_log.sql) — Checks and enables `ARCHIVELOG` mode on the root container
- [`05_verify.sql`](database/setup/05_verify.sql) — Runs verification queries confirming PDB status, storage allocation, and archive mode

---

## Phase III Evidence Screenshots (`screenshots/`)

### Task 2: PDB Admin Connection (`abdelgafar_admin` on `d_28874_abdelgafar_chess_db`)
<img width="1566" height="842" alt="task2_admin_connection" src="https://github.com/user-attachments/assets/24464da0-75d3-4318-9592-8151dd93b0be" />


---

### Task 5: Tablespaces & User Storage Quotas (`CHESS_DATA`, `CHESS_IDX`, `CHESS_TEMP`)
<img width="1562" height="842" alt="task5_tablespaces" src="https://github.com/user-attachments/assets/15d5c9cb-b88c-4ccf-9c16-3cf7169a7b58" />


---

### Task 6: Final Database, Tablespace & ARCHIVELOG Verification
<img width="1562" height="842" alt="task6_verification" src="https://github.com/user-attachments/assets/b7e2191e-6ef3-44bd-a2a0-ebe0eb4b7a29" />

---
## Phase IV: Database Implementation, Data Loading & Verification

### 1. Schema, Constraints, Indexes & Views (`database/ddl/`)
- [`01_create_tables.sql`](database/ddl/01_create_tables.sql) — Creates the 7 BCNF-normalized tables (`PLAYERS`, `TOURNAMENTS`, `REGISTRATIONS`, `ROUNDS`, `MATCHES`, `RATING_HISTORY`, `FAIR_PLAY_ALERTS`) in `CHESS_DATA`.
- [`02_constraints.sql`](database/ddl/02_constraints.sql) — Enforces `PRIMARY KEY`, `FOREIGN KEY` (`ON DELETE CASCADE`, `ON DELETE SET NULL`, `NO ACTION`), `UNIQUE`, `CHECK`, and `NOT NULL` constraints (81 active constraints).
- [`03_indexes.sql`](database/ddl/03_indexes.sql) — Creates standard, composite, and function-based indexes in `CHESS_IDX` and compares `EXPLAIN PLAN` execution paths.
- [`04_views.sql`](database/ddl/04_views.sql) — Creates reporting views (`VW_MATCH_DETAILS_REPORT`, `VW_TOURNAMENT_STANDINGS_SUMMARY`, `VW_OPEN_FAIR_PLAY_ALERTS`).

### 2. Staging, Data Cleaning & Table Population (`database/dml/`)
- [`05_staging_load.sql`](database/dml/05_staging_load.sql) — Loads 160 raw rows into `STG_CHESS_RAW` with intentional whitespace, casing variants, and duplicates.
- [`06_clean.sql`](database/dml/06_clean.sql) — Cleans staging records into `STG_CHESS_CLEAN` (143 whitespace/case rows trimmed, 48 casing variants normalized, 40 duplicate records removed -> 120 unique clean records).
- [`07_load_tables.sql`](database/dml/07_load_tables.sql) — Populates parent tables before child tables (`PLAYERS`: 120, `TOURNAMENTS`: 4, `REGISTRATIONS`: 120, `ROUNDS`: 16, `MATCHES`: 120, `RATING_HISTORY`: 120, `FAIR_PLAY_ALERTS`: 120).

### 3. Integrity Testing, Queries & Design Documentation
- **Constraint & Cascade Tests (`database/tests/`):**
  - [`08_constraint_tests.sql`](database/tests/08_constraint_tests.sql) — Verifies rejection of invalid inserts (`ORA-00001`, `ORA-02290`, `ORA-02291`).
  - [`09_cascade_tests.sql`](database/tests/09_cascade_tests.sql) — Validates `NO ACTION` (`ORA-02292`), `ON DELETE SET NULL`, and `ON DELETE CASCADE` behaviors.
  - [`10_validation.sql`](database/tests/10_validation.sql) — Confirms row counts, zero orphan records, `ENABLED`/`VALIDATED` constraint status, and analytical queries (`JOIN`, `GROUP BY`, `Subquery`, and Views).
- **Design Documentation (`docs/design/`):**
  - [`data_dictionary.md`](docs/design/data_dictionary.md) — Complete column specifications, constraints, and referential integrity rules.
  - [`erd.png`](docs/design/erd.png) — Final Crow's-foot Entity-Relationship Diagram.

### 4. Phase IV Evidence Screenshots (`screenshots/`)
- `08_constraint_tests.png` — Constraint violation test outputs on `D_28874_ABDELGAFAR_CHESS_DB`

<img width="1567" height="847" alt="08_constraint_tests sql" src="https://github.com/user-attachments/assets/c63da03f-390c-4240-a393-e4f39bfa071e" />

- `09_cascade_tests.png` — Referential delete rule (`NO ACTION`, `SET NULL`, `CASCADE`) verification

<img width="1571" height="852" alt="09_cascade_tests sql" src="https://github.com/user-attachments/assets/fe776928-cc15-43a7-b2fd-10ab58f3d9c7" />

- `10_validation.png` — Final row counts, zero orphan checks, and enabled constraints verification

<img width="1565" height="842" alt="10_validation sql" src="https://github.com/user-attachments/assets/781931b6-ff6e-4d68-8cbc-d3b7e67e08e5" />

---

## Phase V: PL/SQL Development & Analytics

### 1. PL/SQL Objects, Functions, Package & Procedures
- **Functions (`plsql/functions/`):** `01_fn_calc_elo_delta.sql`, `02_fn_is_player_eligible.sql`, `03_fn_get_player_win_rate.sql`, `04_fn_get_tournament_leader.sql`
- **Package (`plsql/packages/`):** `01_pkg_chess_arena.sql` (Spec, Body, and private helper subprogram)
- **Procedures (`plsql/procedures/`):** `01_prc_register_player_tourney.sql`, `02_prc_record_match_result.sql`, `03_prc_batch_recalculate_elo.sql` (Explicit Cursor + `BULK COLLECT` + `FORALL`), `04_prc_close_fair_play_alert.sql`
- **Design & Test Scripts:** [`plsql/README.md`](plsql/README.md), [`tests/01_compile_and_test_plsql.sql`](tests/01_compile_and_test_plsql.sql)

### 2. Window Functions (`plsql/analytics/`)
- [`01_rank_players_by_country.sql`](plsql/analytics/01_rank_players_by_country.sql) (`RANK` & `DENSE_RANK`)
- [`02_lag_lead_rating_comparison.sql`](plsql/analytics/02_lag_lead_rating_comparison.sql) (`LAG` & `LEAD`)
- [`03_running_total_elo_delta.sql`](plsql/analytics/03_running_total_elo_delta.sql) (`SUM() OVER` running total)
- [`04_round_match_ranking.sql`](plsql/analytics/04_round_match_ranking.sql) (`ROW_NUMBER` & `RANK`)

### 3. Phase V Evidence Screenshots (`screenshots/`)

#### 3.1 PL/SQL Compilation, Exception Handling & Rollback Verification
<img width="1610" height="840" alt="01_compile_and_test_plsql sql" src="https://github.com/user-attachments/assets/515e8101-2963-44ff-aac9-32caf5096ac5" />


#### 3.2 Window Function 1 — Player Ranking by Country (`RANK` & `DENSE_RANK`)
<img width="1615" height="847" alt="01_rank_players_by_country  sql" src="https://github.com/user-attachments/assets/51f66223-f518-41ce-b451-5497d1bb1555" />


#### 3.3 Window Function 2 — Rating Comparison Across Matches (`LAG` & `LEAD`)
<img width="1617" height="850" alt="02_lag_lead_rating_comparison sql" src="https://github.com/user-attachments/assets/c69b858c-2d57-4f14-ac2e-fc87b710ef92" />


#### 3.4 Window Function 3 — Cumulative Elo Delta (`SUM() OVER`)
<img width="1617" height="842" alt="03_running_total_elo_delta sql" src="https://github.com/user-attachments/assets/a0d668aa-4fb1-4658-b06a-a0bfcd91195f" />


#### 3.5 Window Function 4 — Match Ranking per Round (`ROW_NUMBER` & `RANK`)
<img width="1616" height="840" alt="04_round_match_ranking sql" src="https://github.com/user-attachments/assets/6e8283f3-5ef0-4f95-b9a0-995200b3b337" />

---

---

---

## Phase VI: Advanced Programming, Performance Tuning, Auditing & Security

### Overview
Phase VI implements proactive DML restriction enforcement, autonomous audit logging, SQL performance profiling via `SQL_TRACE` and `TKPROF`, and access control testing on the pluggable database `D_28874_ABDELGAFAR_CHESS_DB`.

### Key Components Implemented
1. **DML Restriction & Holiday Enforcement (`HOLIDAYS`, `fn_is_restricted_day`, `trg_players_rule_cpd`)**:
   - Protects `PLAYERS` by blocking unauthorized DML operations (`INSERT`, `UPDATE`, `DELETE`) during restricted days/holidays (`DENIED` in `AUDIT_LOG`), while permitting authorized administrative updates (`ALLOWED`).
2. **Autonomous Audit Logging (`AUDIT_LOG`)**:
   - Records DML execution attempts (`AUDIT_ID`, `DB_USER`, `EVENT_TIME`, `TABLE_NAME`, `OPERATION`, `STATUS`, `DETAILS`) independently so both allowed and denied actions remain visible for auditing.
3. **Security & Access Control Testing**:
   - Tests restricted/unauthorized DML attempts on `PLAYERS` and verifies table constraint and privilege enforcement (`ORA-01400` / access control checks).
4. **Performance Analysis (`SQL_TRACE` & `TKPROF`)**:
   - Compares two analytical transactions (`TX1` and `TX2`) using `TKPROF` (`sys=no sort=prsela,exeela,fchela`), showing `Parse`, `Execute`, `Fetch`, `Elapsed` (`0.02s` vs `0.00s`), `Query` (`25` consistent buffer gets), `Disk` (`0`), `Rows` (`120`), and `WINDOW NOSORT` execution on `PLAYERS`.

---

## Screenshots & Verification Evidence

The screenshots below document Phase VI execution on `D_28874_ABDELGAFAR_CHESS_DB`:

### 1. TKPROF Command Execution
Running `TKPROF` on `orcl_ora_29596.trc` and `orcl_ora_29596_TX2.trc` to generate `tx1_tkprof.txt` and `tx2_tkprof.txt`:

<img width="1887" height="452" alt="phase6_tkprof_comparison" src="https://github.com/user-attachments/assets/88bf9422-a796-4ec2-911c-774a236da568" />


### 2. TKPROF Execution Statistics (`TX1` vs `TX2`)
Side-by-side comparison of `tx1_tkprof.txt` (left) and `tx2_tkprof.txt` (right) in VS Code showing `Parse`, `Execute`, `Fetch`, `Elapsed`, `Disk`, `Query`, and `Rows`:

<img width="1917" height="985" alt="phase6_tkprof_output" src="https://github.com/user-attachments/assets/34867613-9dcc-4728-823f-d40d8b1741d7" />


### 3. Audit Log (`ALLOWED` DML & Summary Counts)
Verification of permitted `UPDATE` execution (`ALLOWED`) and aggregated counts (`TOTAL_ATTEMPTS = 1`) from `AUDIT_LOG`:

<img width="1620" height="841" alt="phase6_audit_and_tests" src="https://github.com/user-attachments/assets/ada6ab28-f7ff-4e9e-9e16-86c812d687ac" />


### 4. Audit Log (`DENIED` & `ALLOWED` DML Records)
Verification of `DENIED` (`DELETE`, `UPDATE`, `INSERT`) and `ALLOWED` (`UPDATE`) entries on `PLAYERS` in `D_28874_ABDELGAFAR_CHESS_DB`:

<img width="1617" height="842" alt="phase6_denied_and_sqli" src="https://github.com/user-attachments/assets/ebcb6142-a58d-4fc5-a6b9-6722f0d26f4d" />


### 5. Restricted DML Attempt on `PLAYERS`
Execution test of an unauthorized `INSERT` statement targeting `abdelgafar_admin.players`:

<img width="1615" height="846" alt="phase6_access_control" src="https://github.com/user-attachments/assets/ca711860-ad46-48af-b8b3-1b2af11ee5b0" />

---

## Phase VII — Data Pipeline & Live Streamlit Innovation

### 1. End-to-End Data Pipeline Architecture
<img width="5130" height="3090" alt="Code_Generated_Image" src="https://github.com/user-attachments/assets/2b94bd19-d038-460e-b429-819f6f2a0235" />


### 2. Live Streamlit Application Demo
<img width="1886" height="897" alt="streamlit_live_demo" src="https://github.com/user-attachments/assets/25ebe2f2-ee94-4f23-bf30-e714f52d565a" />
---
<img width="1536" height="902" alt="streamlit live demo" src="https://github.com/user-attachments/assets/5305b760-0d19-4abb-8af5-cca97efc65df" />
---
<img width="1416" height="771" alt="streamlit live deom3" src="https://github.com/user-attachments/assets/4879f8b8-2910-4ba1-9048-a5a61349d0e8" />


## Repository Structure

```text
## Repository Structure

```text
abdelgafar_28874_chessArena/
├── docs/
│   ├── business_process/
│   │   ├── business_process_diagram.pdf
│   │   └── business_process_explanation.pdf
│   └── design/
│       ├── data_dictionary.md
│       └── erd.png
├── database/
│   ├── setup/
│   │   ├── 01_create_pdb.sql
│   │   ├── 02_create_user.sql
│   │   ├── 03_tablespaces.sql
│   │   ├── 04_archive_log.sql
│   │   └── 05_verify.sql
│   ├── ddl/
│   │   ├── 01_create_tables.sql
│   │   ├── 02_constraints.sql
│   │   ├── 03_indexes.sql
│   │   └── 04_views.sql
│   ├── dml/
│   │   ├── 05_staging_load.sql
│   │   ├── 06_clean.sql
│   │   └── 07_load_tables.sql
│   └── tests/
│       ├── 08_constraint_tests.sql
│       ├── 09_cascade_tests.sql
│       └── 10_validation.sql
├── plsql/
│   ├── README.md
│   ├── functions/
│   │   ├── 01_fn_calc_elo_delta.sql
│   │   ├── 02_fn_is_player_eligible.sql
│   │   ├── 03_fn_get_player_win_rate.sql
│   │   └── 04_fn_get_tournament_leader.sql
│   ├── packages/
│   │   └── 01_pkg_chess_arena.sql
│   ├── procedures/
│   │   ├── 01_prc_register_player_tourney.sql
│   │   ├── 02_prc_record_match_result.sql
│   │   ├── 03_prc_batch_recalculate_elo.sql
│   │   └── 04_prc_close_fair_play_alert.sql
│   └── analytics/
│       ├── 01_rank_players_by_country.sql
│       ├── 02_lag_lead_rating_comparison.sql
│       ├── 03_running_total_elo_delta.sql
│       └── 04_round_match_ranking.sql
├── tests/
│   └── 01_compile_and_test_plsql.sql
├── queries/
│   └── analytical_queries.sql
├── screenshots/
│   ├── task2_admin_connection.png
│   ├── task5_tablespaces.png
│   ├── task6_verification.png
│   ├── 08_constraint_tests.sql.png
│   ├── 09_cascade_tests.sql.png
│   ├── 10_validation.sql.png
│   ├── 01_compile_and_test_plsql.sql.png
│   ├── 01_rank_players_by_country.sql.png
│   ├── 02_lag_lead_rating_comparison.sql.png
│   ├── 03_running_total_elo_delta.sql.png
│   └── 04_round_match_ranking.sql.png
└── README.md

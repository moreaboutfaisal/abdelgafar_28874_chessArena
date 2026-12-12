# ChessArena Rwanda — Tournament Management, Elo Rating & Fair-Play Monitoring System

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

## Repository Structure

```text
abdelgafar_28874_chessArena/
├── database/
│   └── setup/
│       ├── 01_create_pdb.sql
│       ├── 02_create_user.sql
│       ├── 03_tablespaces.sql
│       ├── 04_archive_log.sql
│       └── 05_verify.sql
├── screenshots/
│   ├── task2_admin_connection.png
│   ├── task5_tablespaces.png
│   └── task6_verification.png
└── README.md

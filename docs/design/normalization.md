# Normalization & Raw-to-3NF Mapping (`UNF -> 1NF -> 2NF -> 3NF`)

## 1. Identified Entities & Relationships
- **TOURNAMENT:** Represents each distinct tournament (`Event`). One tournament hosts many games (`1:N`).
- **TIME_CONTROL:** Represents each distinct time control format (`TimeControl`, such as `60+0` or `300+0`). One time control is used in many games (`1:N`).
- **PLAYER:** Represents each unique player username (`White` or `Black`).
- **GAME:** Represents one chess game (`Site` as unique game link).
- **GAME_PLAYER:** Junction/associative table resolving the many-to-many relationship between `GAME` and `PLAYER` (`WHITE` and `BLACK` sides in each game), holding `elo_rating` and `rating_diff`.

---

## 2. Step-by-Step Normalization (`UNF -> 1NF -> 2NF -> 3NF`)

### UNF (Unnormalized Form)
Each game row repeats player role attributes (`White`/`Black` with their Elos and rating diffs) and includes tournament and time control directly on every game record.

| Site | Event | White | Black | WhiteElo | BlackElo | WhiteRatingDiff | BlackRatingDiff | UTCDate | UTCTime | TimeControl | Result | Termination |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| https://lichess.org/sample1 | Rated Blitz tournament https://lichess.org/tournament/6s4Kam1V | user_1 | user_2 | 1620 | 1615 | +6 | -6 | 2015-05-09 | 00:02:10 | 300+0 | 1-0 | Normal |
| https://lichess.org/sample2 | Rated Blitz tournament https://lichess.org/tournament/6s4Kam1V | user_3 | user_1 | 1690 | 1626 | -5 | +5 | 2015-05-09 | 00:15:40 | 300+0 | 0-1 | Time forfeit |
| https://lichess.org/sample3 | Rated Bullet tournament https://lichess.org/tournament/UQJB4Cu2 | user_4 | user_5 | 1450 | 1465 | +7 | -7 | 2015-05-10 | 12:10:00 | 60+0 | 1/2-1/2 | Normal |
| https://lichess.org/sample4 | Rated Bullet tournament https://lichess.org/tournament/UQJB4Cu2 | user_6 | user_7 | 1520 | 1500 |  |  | 2015-05-10 | 12:30:15 | 60+0 | 1-0 | Abandoned |

*(Tip for your 5-minute demo: pick any exact row from `data/raw/lichess_sample.csv` and point out where each field goes.)*

### 1NF (First Normal Form)
- **Change:** Split `White` and `Black` participant sides into separate atomic rows per `(game_site, side)` with single atomic values per column.
- **Dependency removed:** Removed the repeating side-pair attribute group (`White*` and `Black*`) so each side role appears as its own row.

| game_site | side | player_username | elo | rating_diff | event_name | time_control | utc_date | utc_time | result | termination |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| https://lichess.org/sample1 | WHITE | user_1 | 1620 | +6 | Rated Blitz tournament https://lichess.org/tournament/6s4Kam1V | 300+0 | 2015-05-09 | 00:02:10 | 1-0 | Normal |
| https://lichess.org/sample1 | BLACK | user_2 | 1615 | -6 | Rated Blitz tournament https://lichess.org/tournament/6s4Kam1V | 300+0 | 2015-05-09 | 00:02:10 | 1-0 | Normal |
| https://lichess.org/sample2 | WHITE | user_3 | 1690 | -5 | Rated Blitz tournament https://lichess.org/tournament/6s4Kam1V | 300+0 | 2015-05-09 | 00:15:40 | 0-1 | Time forfeit |
| https://lichess.org/sample2 | BLACK | user_1 | 1626 | +5 | Rated Blitz tournament https://lichess.org/tournament/6s4Kam1V | 300+0 | 2015-05-09 | 00:15:40 | 0-1 | Time forfeit |

### 2NF (Second Normal Form)
- **Change:** Moved game-level columns (`event_name`, `time_control`, `utc_date`, `utc_time`, `result`, `termination`) into `GAME` (keyed by `game_site`), keeping `elo` and `rating_diff` in `GAME_PLAYER` (keyed by `game_site, side`).
- **Dependency removed:** Removed partial dependencies where game-level attributes depended only on `game_site` rather than the full composite key `(game_site, side)`.

### 3NF (Third Normal Form)
- **Change:** Extracted `TOURNAMENT`, `TIME_CONTROL`, and `PLAYER` into separate tables linked by foreign keys.
- **Dependency removed:** Removed transitive dependencies where tournament (`event_name`), time control (`time_control`), and player usernames were repeated across rows instead of referencing standalone entities.

---

## 3. Raw Column Mapping & Phase IV Cleaning Checklist

| Raw Column | Target Table.Column | Mapping Action | Phase IV Type Conversion & Cleaning |
| :--- | :--- | :--- | :--- |
| `Event` | `TOURNAMENT.event_name` (via `GAME.tournament_id`) | Map | Trim text; enforce unique tournament entries |
| `Site` | `GAME.site_url` | Map | Trim text; enforce unique game link |
| `White` | `GAME_PLAYER.player_id` (`side = 'WHITE'`) | Map via `PLAYER.username` | Lookup/insert player username; set side to `WHITE` |
| `Black` | `GAME_PLAYER.player_id` (`side = 'BLACK'`) | Map via `PLAYER.username` | Lookup/insert player username; set side to `BLACK` |
| `Result` | `GAME.result` | Map | Validate allowed outcomes (`1-0`, `0-1`, `1/2-1/2`) |
| `WhiteElo` | `GAME_PLAYER.elo_rating` (`side = 'WHITE'`) | Map | Convert text to number; validate rating range |
| `BlackElo` | `GAME_PLAYER.elo_rating` (`side = 'BLACK'`) | Map | Convert text to number; validate rating range |
| `WhiteRatingDiff` | `GAME_PLAYER.rating_diff` (`side = 'WHITE'`) | Map | Convert text to number; handle 532 missing values |
| `BlackRatingDiff` | `GAME_PLAYER.rating_diff` (`side = 'BLACK'`) | Map | Convert text to number; handle 532 missing values |
| `UTCDate` | `GAME.utc_date` | Map | Convert text (`YYYY-MM-DD`) to `DATE` |
| `UTCTime` | `GAME.utc_time` | Map | Validate time format (`HH24:MI:SS`) |
| `TimeControl` | `TIME_CONTROL.control_code` (via `GAME.time_control_id`) | Map | Trim text; enforce unique time controls (`60+0`, `300+0`) |
| `Termination` | `GAME.termination` | Map | Validate allowed statuses (`Normal`, `Time forfeit`, `Abandoned`) |

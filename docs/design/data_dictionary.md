# Logical Data Dictionary (3NF)

> Note: Oracle data types and sizes are omitted in Phase II and will be added in Phase IV.

## 1. TOURNAMENT
| Column | Meaning | Required | Unique | Key / Notes |
| :--- | :--- | :--- | :--- | :--- |
| `tournament_id` | Internal identifier for a tournament | Yes | Yes | Primary Key |
| `event_name` | Official tournament event name | Yes | Yes | Natural key |

## 2. TIME_CONTROL
| Column | Meaning | Required | Unique | Key / Notes |
| :--- | :--- | :--- | :--- | :--- |
| `time_control_id` | Internal identifier for a time control format | Yes | Yes | Primary Key |
| `control_code` | Base time and increment (e.g., `60+0`, `300+0`) | Yes | Yes | Natural key |

## 3. PLAYER
| Column | Meaning | Required | Unique | Key / Notes |
| :--- | :--- | :--- | :--- | :--- |
| `player_id` | Internal identifier for a player | Yes | Yes | Primary Key |
| `username` | Lichess account username | Yes | Yes | Natural key |

## 4. GAME
| Column | Meaning | Required | Unique | Key / Notes |
| :--- | :--- | :--- | :--- | :--- |
| `game_id` | Internal identifier for a single game | Yes | Yes | Primary Key |
| `site_url` | Unique URL of the game | Yes | Yes | Unique key |
| `tournament_id` | Tournament where the game took place | Yes | No | Foreign Key -> `TOURNAMENT.tournament_id` |
| `time_control_id` | Time control used in the game | Yes | No | Foreign Key -> `TIME_CONTROL.time_control_id` |
| `utc_date` | Game date in UTC | Yes | No | Match date |
| `utc_time` | Game start time in UTC | Yes | No | Match time |
| `result` | Final game outcome (`1-0`, `0-1`, `1/2-1/2`) | Yes | No | Outcome |
| `termination` | How the game ended (`Normal`, `Time forfeit`, `Abandoned`) | Yes | No | End reason |

## 5. GAME_PLAYER
| Column | Meaning | Required | Unique | Key / Notes |
| :--- | :--- | :--- | :--- | :--- |
| `game_id` | Game identifier | Yes | No | Composite PK (part 1) & FK -> `GAME.game_id` |
| `side` | Side played (`WHITE` or `BLACK`) | Yes | No | Composite PK (part 2); `(game_id, side)` is unique |
| `player_id` | Player on that side | Yes | No | Foreign Key -> `PLAYER.player_id` |
| `elo_rating` | Player Elo rating during the game | Yes | No | Rating value |
| `rating_diff` | Change in player Elo rating after the game | No | No | Optional (532 missing in raw data) |

## Cardinality & Optionality (Crow's-Foot)
- `TOURNAMENT` (1) --- (0..N) `GAME`
- `TIME_CONTROL` (1) --- (0..N) `GAME`
- `GAME` (1) --- (1..2) `GAME_PLAYER`
- `PLAYER` (1) --- (0..N) `GAME_PLAYER`

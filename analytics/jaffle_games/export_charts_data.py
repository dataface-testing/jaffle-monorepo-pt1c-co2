"""Export dbt mart tables for dbt Charts Cloud's file based source."""

from pathlib import Path

import duckdb


PROJECT_DIR = Path(__file__).resolve().parent
DATABASE = PROJECT_DIR / "jaffle_games.duckdb"
OUTPUT_DIR = PROJECT_DIR / "data"
MART_ORDER = {
    "mart_data_quality": "source_feed, rule_name",
    "mart_live_ops_health": "released_date DESC, title_name, app_version",
    "mart_monetization": "activity_month, title_name, purchase_category",
    "mart_player_leaderboard": "title_id, leaderboard_id, rank_in_leaderboard",
    "mart_player_retention": "registration_cohort_month, acquisition_channel, week_offset",
    "mart_studio_kpis": "activity_month",
    "mart_title_performance": "activity_month, title_name",
}
MARTS = tuple(MART_ORDER)


def main() -> None:
    if not DATABASE.exists():
        raise SystemExit("Run `dbt seed --profiles-dir .` and `dbt run --profiles-dir .` first.")

    OUTPUT_DIR.mkdir(exist_ok=True)
    connection = duckdb.connect(str(DATABASE), read_only=True)
    available = {
        row[0]
        for row in connection.execute(
            "SELECT table_name FROM information_schema.tables WHERE table_schema = 'main'"
        ).fetchall()
    }
    missing = sorted(set(MARTS) - available)
    if missing:
        raise SystemExit(f"Missing mart tables in {DATABASE.name}: {', '.join(missing)}")

    for mart in MARTS:
        output = (OUTPUT_DIR / f"{mart}.csv").as_posix().replace("'", "''")
        connection.execute(
            f"COPY (SELECT * FROM \"{mart}\" ORDER BY {MART_ORDER[mart]}) "
            f"TO '{output}' (HEADER, DELIMITER ',')"
        )
        print(f"Exported {mart} → data/{mart}.csv")


if __name__ == "__main__":
    main()

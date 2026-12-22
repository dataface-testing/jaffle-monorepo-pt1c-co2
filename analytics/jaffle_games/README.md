# Jaffle Games — analytics dbt project

dbt models for Jaffle Games, a ~180-person studio shipping and operating
live-service games across an eight-title portfolio on six storefronts.
Eleven raw extracts arrive as seeds (12 months ending 2026-08-05); the project
builds staging, intermediate, core and stakeholder marts on top of them.

Runs on DuckDB: `profiles.yml` is checked in and holds no credentials.

```
dbt deps
dbt build --profiles-dir .
```

`dbt build` writes `jaffle_games.duckdb` next to this file.

## dbt Charts

The boards in `charts/` read committed CSV exports of the dbt marts. This
lets dbt Charts Cloud render the project even though the dbt profile uses a
local DuckDB database. To refresh the board data after changing seeds or
models, run these commands from this directory:

```sh
dbt seed --profiles-dir .
dbt run --profiles-dir .
python export_charts_data.py
```

Run `dct serve` here to preview the boards locally.

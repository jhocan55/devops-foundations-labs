# devops-foundations-labs

Hands-on fundamentals from my DevOps engineering training (DataScientest), consolidated
into one repo: relational databases, NoSQL, and Linux shell scripting. Each lab is
self-contained — a `docker compose up` gives you the database, the scripts do the rest.

> The container credentials committed here (`dst123` etc.) are lab-only: they configure
> the throwaway local containers that the compose files themselves create. Nothing here
> connects to a real system.

## 🐘 [`sql/`](sql/) — PostgreSQL

- [`docker-compose.yaml`](sql/docker-compose.yaml) — PostgreSQL instance for the labs
- [`creation_tables.sql`](sql/creation_tables.sql) + [`examen.sql`](sql/examen.sql) — schema design and seed data
- [`QuestionsPartie2.sql`](sql/QuestionsPartie2.sql) — the interesting part: JOINs, aggregations, GROUP BY/HAVING, subqueries
- [`execute_queries.py`](sql/execute_queries.py) — running the same queries from Python
- [`backup.sh`](sql/backup.sh) — `pg_dump` backup automation; [`examen_sql_backup.sql`](sql/examen_sql_backup.sql) is a restorable dump
- [`NOTES.md`](sql/NOTES.md) — my study notes

```bash
cd sql && docker compose up -d
psql -h localhost -U daniel -d dst_db -f creation_tables.sql
```

## 🍃 [`mongodb/`](mongodb/) — MongoDB + PyMongo

- [`docker-compose.yml`](mongodb/docker-compose.yml) — MongoDB instance
- [`main_mongo.py`](mongodb/main_mongo.py) — CRUD, collections, insert/update/delete with PyMongo
- [`sample_training_queries.py`](mongodb/sample_training_queries.py) — query exercises: filters, projections, regex, aggregations
- [`weather.py`](mongodb/weather.py) — working with a real-world dataset
- [`NOTES.md`](mongodb/NOTES.md) — my study notes

The exercises use MongoDB's public [`sample_training`](https://www.mongodb.com/docs/atlas/sample-data/sample-training/)
dataset (not committed — ~80 MB); `mongoimport` the collections you need.

## 🐚 [`bash/`](bash/) — Linux shell scripting

- [`exam.sh`](bash/exam.sh) — arrays, functions, date arithmetic, log generation; scheduled via [`cron.txt`](bash/cron.txt)
- [`exam_jq.sh`](bash/exam_jq.sh) — JSON wrangling with `jq`: selection, filtering, computed fields (dataset: any Star Wars-style `people.json`)

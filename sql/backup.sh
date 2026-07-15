#!/bin/bash

PGPASSWORD=datascientest pg_dump -h localhost -p 5432 -U daniel -d examen_sql > backup_examen_pokemon.sql

import psycopg2
from psycopg2 import Error
import pandas as pd
import sys

# Database connection parameters
db_params = {
    "host": "localhost",
    "database": "examen_sql",
    "user": "daniel",
    "password": "datascientest"
}

# SQL queries from Part 2
queries = {
    "Query 1 - Type Count": """
        SELECT t.name_type AS type, COUNT(pt.pokedex_number) AS count
        FROM Types t
        JOIN PokemonType pt ON t.type_id = pt.type_id
        GROUP BY t.name_type
        ORDER BY count DESC;
    """,
    
    "Query 2 - High Base Total": """
        SELECT name, base_total
        FROM Pokemon
        WHERE base_total > 600
        ORDER BY base_total DESC;
    """,
    
    "Query 3 - Average Base Total by Type": """
        SELECT t.name_type AS type, AVG(p.base_total) AS average_base_total
        FROM Pokemon p
        JOIN PokemonType pt ON p.pokedex_number = pt.pokedex_number
        JOIN Types t ON pt.type_id = t.type_id
        GROUP BY t.name_type
        ORDER BY average_base_total ASC;
    """,
    
    "Query 4 - Overgrow Pokemon": """
        SELECT p.name AS name, p.base_total
        FROM Pokemon p
        JOIN PokemonAbility pa ON p.pokedex_number = pa.pokedex_number
        JOIN Abilities a ON pa.ability_id = a.ability_id
        WHERE a.name_ability = 'Overgrow'
        ORDER BY p.base_total DESC;
    """,
    
    "Query 5 - Pokemon Types": """
        SELECT p.name AS name, t1.name_type AS primary_type, t2.name_type AS secondary_type
        FROM Pokemon p
        LEFT JOIN (
            SELECT pt.pokedex_number, t.name_type
            FROM PokemonType pt
            JOIN Types t ON pt.type_id = t.type_id
            WHERE pt.type_id = (
                SELECT MIN(pt2.type_id) 
                FROM PokemonType pt2 
                WHERE pt.pokedex_number = pt2.pokedex_number
            )
        ) t1 ON p.pokedex_number = t1.pokedex_number
        LEFT JOIN (
            SELECT pt.pokedex_number, t.name_type
            FROM PokemonType pt
            JOIN Types t ON pt.type_id = t.type_id
            WHERE pt.type_id = (
                SELECT MAX(pt2.type_id) 
                FROM PokemonType pt2 
                WHERE pt.pokedex_number = pt2.pokedex_number
            )
            AND pt.type_id != (
                SELECT MIN(pt3.type_id) 
                FROM PokemonType pt3 
                WHERE pt.pokedex_number = pt3.pokedex_number
            )
        ) t2 ON p.pokedex_number = t2.pokedex_number
        ORDER BY p.name;
    """,
    
    "Query 6 - Stats Comparison": """
        SELECT p.name, p.generation, p.base_total,
        ROUND(gen_avg.avg_total_stats, 2) as generation_average,
        CASE 
            WHEN p.base_total > gen_avg.avg_total_stats THEN 'Superior'
            WHEN p.base_total < gen_avg.avg_total_stats THEN 'Inferior'
            ELSE 'Equal'
        END as comparison_to_average
        FROM Pokemon p
        JOIN (
            SELECT generation, AVG(base_total) AS avg_total_stats
            FROM Pokemon
            GROUP BY generation
        ) gen_avg ON p.generation = gen_avg.generation
        ORDER BY p.generation ASC, p.name ASC;
    """,
    
    "Query 7 - Strong Fire Pokemon": """
        SELECT p.name AS name, s.attack, t.name_type AS type
        FROM Pokemon p
        JOIN Stats s ON p.pokedex_number = s.pokedex_number
        JOIN PokemonType pt ON p.pokedex_number = pt.pokedex_number
        JOIN Types t ON pt.type_id = t.type_id
        WHERE LOWER(t.name_type) = LOWER('fire') AND s.attack > 100
        ORDER BY s.attack DESC;
    """
}

def test_connection():
    try:
        connection = psycopg2.connect(**db_params)
        cursor = connection.cursor()
        cursor.execute('SELECT 1')
        cursor.close()
        connection.close()
        return True
    except Exception as e:
        print(f"Connection test failed: {e}")
        return False

def execute_queries():
    """
    Connects to the database and executes the SQL queries defined in the queries dictionary.
    """
    if not test_connection():
        print("Failed to connect to database. Please check your connection parameters.")
        sys.exit(1)

    connection = None
    try:
        # Connect to database
        connection = psycopg2.connect(**db_params)
        cursor = connection.cursor()
        
        # Test if connection is active
        cursor.execute('SELECT 1')
        
        # Execute each query
        for query_name, query in queries.items():
            print(f"\n{'='*50}") # To separate query results
            print(f"{query_name}") # Print query name
            print(f"{'='*50}") # To separate query results
            
            # Execute and fetch results
            df = pd.read_sql_query(query, connection)
            
            if df.empty:
                print("No results found for this query.")
            else:
                # Set display options for better output
                pd.set_option('display.max_rows', None)
                pd.set_option('display.max_columns', None)
                pd.set_option('display.width', None)
                print(df.to_string(index=True)) # Print results without index
            
            print(f"\nNumber of rows returned: {len(df)}") 
            
    except (Exception, Error) as error:
        print(f"Error while executing queries: {error}")
        if connection:
            connection.rollback()
    finally:
        if connection:
            cursor.close()
            connection.close()
            print("\nDatabase connection closed.")

if __name__ == "__main__":
    print("Testing database connection...")
    if test_connection():
        print("Database connection successful!")
        print("\nExecuting SQL queries...")
        execute_queries()
    else:
        print("Failed to establish database connection. Please check your settings.")

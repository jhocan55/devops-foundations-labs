# Working in databases with PostgreSQL

## SQL - Implémentation d'une base de données relationnelle

To use SQL, we will use the Docker image of PostgreSQL with the following `docker-compose.yaml` file:

```yaml
version: '3.8'
services:
  db:
    container_name: pg_container
    image: postgres:16-alpine
    restart: always
    environment:
      POSTGRES_USER: daniel
      POSTGRES_PASSWORD: datascientest
      POSTGRES_DB: dst_db
    ports:
      - "5432:5432"
  pgadmin:
    container_name: pgadmin4_container
    image: dpage/pgadmin4
    restart: always
    environment:
      PGADMIN_DEFAULT_EMAIL: daniel@datascientest.com
      PGADMIN_DEFAULT_PASSWORD: data_engineer
    ports:
      - "5050:80"
```

With the previous 2 services are up db and pgadmin

Then after this we need 3 terminals, one to the VM, another to the Docker container shell, and the PostgreSQL shell:

```bash
docker exec -it pg_container bash
```

In the same shell use the next command:

```bash
psql -h localhost -U daniel dst_db
```

Then the output is the next:

```bash
ubuntu@ip-172-31-28-162:~/DB$ docker exec -it pg_container bash
232b1491d754:/# 
232b1491d754:/# psql -h localhost -U daniel dst_db
psql (16.6)
Type "help" for help.

dst_db=#
```

Using the command `\l` to list the databases available:

```sql
dst_db=# \l
                                                   List of databases
   Name    | Owner  | Encoding | Locale Provider |  Collate   |   Ctype    | ICU Locale | ICU Rules | Access privileges 
-----------+--------+----------+-----------------+------------+------------+------------+-----------+-------------------
 chenil_v1 | daniel | UTF8     | libc            | en_US.utf8 | en_US.utf8 |            |           | 
 chenil_v2 | daniel | UTF8     | libc            | en_US.utf8 | en_US.utf8 |            |           | 
 chenil_v3 | daniel | UTF8     | libc            | en_US.utf8 | en_US.utf8 |            |           | 
 chenil_v4 | daniel | UTF8     | libc            | en_US.utf8 | en_US.utf8 |            |           | 
 dst_db    | daniel | UTF8     | libc            | en_US.utf8 | en_US.utf8 |            |           | 
 postgres  | daniel | UTF8     | libc            | en_US.utf8 | en_US.utf8 |            |           | 
 template0 | daniel | UTF8     | libc            | en_US.utf8 | en_US.utf8 |            |           | =c/daniel        +
           |        |          |                 |            |            |            |           | daniel=CTc/daniel
 template1 | daniel | UTF8     | libc            | en_US.utf8 | en_US.utf8 |            |           | =c/daniel        +
           |        |          |                 |            |            |            |           | daniel=CTc/daniel
(8 rows)
```

In case it is locked use the command `\q`.

For the next point, 4 databases will be created:

```sql
-- A executer dans la console PostgreSQL
CREATE DATABASE chenil_v1;
CREATE DATABASE chenil_v2;
CREATE DATABASE chenil_v3;
CREATE DATABASE chenil_v4;
```

To verify they are created use `\l`:

```sql
dst_db=# \l
                                                   List of databases
   Name    | Owner  | Encoding | Locale Provider |  Collate   |   Ctype    | ICU Locale | ICU Rules | Access privileges 
-----------+--------+----------+-----------------+------------+------------+------------+-----------+-------------------
 chenil_v1 | daniel | UTF8     | libc            | en_US.utf8 | en_US.utf8 |            |           | 
 chenil_v2 | daniel | UTF8     | libc            | en_US.utf8 | en_US.utf8 |            |           | 
 chenil_v3 | daniel | UTF8     | libc            | en_US.utf8 | en_US.utf8 |            |           | 
 chenil_v4 | daniel | UTF8     | libc            | en_US.utf8 | en_US.utf8 |            |           | 
 dst_db    | daniel | UTF8     | libc            | en_US.utf8 | en_US.utf8 |            |           | 
 postgres  | daniel | UTF8     | libc            | en_US.utf8 | en_US.utf8 |            |           | 
 template0 | daniel | UTF8     | libc            | en_US.utf8 | en_US.utf8 |            |           | =c/daniel        +
           |        |          |                 |            |            |            |           | daniel=CTc/daniel
 template1 | daniel | UTF8     | libc            | en_US.utf8 | en_US.utf8 |            |           | =c/daniel        +
           |        |          |                 |            |            |            |           | daniel=CTc/daniel
(8 rows)
```

# Using MERISE Model

La méthode MERISE est une méthode française née dans les années 70, développée initialement par Hubert Tardieu. Elle fut ensuite mise en avant dans les années 80, à la demande du ministère de l'Industrie qui souhaitait une méthode de conception des SI.

MERISE est donc une méthode d'analyse et de conception des SI basée sur le principe de la séparation des données et des traitements.

Cette méthode est constituée d'un certain nombre de modèles (ou schémas) qui sont répartis sur trois niveaux :

- Le niveau conceptuel -> Modèle Conceptuel de Données (MCD)
- Le niveau logique ou organisationnel -> Modèle Logique de Données (MLD)
- Le niveau physique -> Modèle Physique de Données (MPD)

## Dictionnaire des données

Vous dressez la liste des attributs propres qu'il estime nécessaires, toujours suivant le besoin de Nathalie, par entité :

### Clients :
- Nom du Client
- Prénom du Client
- ... etc

### Chiens :
- Nom du chien
- ... etc

### Races :
- Nom de la Race

```sql
Clients :

- IdClient # ---> identifiant unique par entité : clef primaire
- NomClient
- PrenomClient
- AdresseClient
- CpClient
- VilleClient
- PaysClient
- TelClient
- EmailClient
```

```sql
Chiens :

- IdChien # ---> identifiant unique par entité : clef primaire
- NomChien
- SexeChien
- NumTatouageChien
- DateNaissanceChien
- CouleurPelageChien
```

```sql
Races :

- IdRace # ---> identifiant unique par entité : clef primaire
- NomRace
```

## Les cardinalités

Une des composantes clés de la méthode Merise est la gestion des relations entre les entités dans un modèle de données, où la notion de cardinalité joue un rôle central.

Les cardinalités définissent le nombre d'instances d'une entité qui peuvent être associées à une instance d'une autre entité dans une relation.

Les cardinalités (min,max) dans la méthode Merise sont exprimées sous la forme de ratios, décrivant le degré de relations entre les entités. Voici les types de cardinalités les plus couramment utilisés :

- Cardinalité 1,1 : Signifie qu'une instance de l'entité A est associée à une et une seule instance de l'entité B, et vice versa. C'est une relation un-à-un (1:1).

_Par exemple, un numéro de sécurité sociale est attribué à une et une seule personne._

- Cardinalité 0,1 : Indique qu'une instance de l'entité A peut être associée à zéro ou une instance de l'entité B. C'est une relation optionnelle un-à-un (0..1:1).

_Par exemple, un employé peut avoir zéro ou un casier, mais chaque casier est attribué à un seul employé._

- Cardinalité 1,N : Signifie qu'une instance de l'entité A peut être associée à une ou plusieurs instances de l'entité B, mais une instance de B est liée à exactement une instance de A. C'est une relation un-à-plusieurs (1:N).

_Par exemple, une mère peut avoir plusieurs enfants, mais chaque enfant a une seule mère._

- Cardinalité 0,N : Indique qu'une instance de l'entité A peut être associée à zéro, une ou plusieurs instances de l'entité B. C'est une relation optionnelle un-à-plusieurs (0..1:N).

_Par exemple, un professeur peut enseigner à aucun cours ou à plusieurs cours._

- Cardinalité N,N : Signifie que plusieurs instances de l'entité A peuvent être associées à plusieurs instances de l'entité B, et vice versa. C'est une relation plusieurs-à-plusieurs (N:N).

_Par exemple, des étudiants peuvent s'inscrire à plusieurs cours, et chaque cours peut avoir plusieurs étudiants inscrits._

## Langage de définition de données (LDD)

Nous allons nous intéresser aux requêtes nécessaires à la création de notre base chenil_v4.

### Création d'une base personnelle (facultatif)

ATTENTION : dans votre serveur, la base chenil_v4 existe déjà, elle a été créée par Jérôme, et vous l'avez restaurée en début de module. De même pour chenil_v1, chenil_v2, chenil_v3, nous vous présentons ici les requêtes à titre indicatif. Vous n'êtes pas obligés de les tester.

En revanche, vous pouvez si vous le souhaiter créer votre propre version : chenil_v5 par exemple, et reproduire toutes les requêtes que nous allons présenter.

Il suffira de remplacer chenil_v4 par chenil_v5 pour toute la suite.

### Création de la base de données

Connectons nous d'abord sur PostgreSQL à l'aide des commandes vu précédemment:

Accédez au CLI PostgreSQL qui s'exécute à l'intérieur du conteneur Docker avec cette commande:

```bash
docker exec -it pg_container bash
```

Créez la base de données chenil_v5:

```bash
createdb -h localhost -U daniel chenil_v5
```

Utilisez cette commande pour vous connecter à la base de données PostgreSQL en utilisant l'utilisateur par défaut que vous avez créé dans le docker compose:

```bash
psql -h localhost -U daniel chenil_v5
```

Super, nous pouvons maintenant passer à la création de nos tables.

## EXAM SQL

| Anime_ID | English_name                 | Score | Genres                                  | Type   | Episodes | Aired                        | Premiered  | Producers                          | Studios        | Source    | Duration         | Rating                           | Ranked | Popularity |
|----------|------------------------------|-------|-----------------------------------------|--------|----------|------------------------------|------------|-----------------------------------|----------------|-----------|------------------|----------------------------------|--------|------------|
| 1        | Cowboy Bebop                 | 8.78  | Action, Adventure, Drama, Sci-Fi, Space | TV     | 26       | Apr 3, 1998 to Apr 24, 1999  | Spring 1998 | Bandai Visual                     | Sunrise        | Original  | 24 min. per ep   | R - 17+ (violence & profanity)  | 28.0   | 39         |
| 2        | Cowboy Bebop: The Movie      | 8.39  | Action, Drama, Sci-Fi, Space            | Movie  | 1        | Sep 1, 2001                  |            | Sunrise, Bandai Visual            | Bones          | Original  | 1 hr. 55 min.    | R - 17+ (violence & profanity)  | 159.0  | 518        |
| 3        | Naruto                       | 7.91  | Action, Adventure, Shounen              | TV     | 220      | Oct 3, 2002 to Feb 8, 2007   | Fall 2002  | TV Tokyo, Shueisha                | Studio Pierrot | Manga     | 23 min. per ep.  | PG-13 - Teens 13 or older       | 660.0  | 8          |
| 4        | One Piece                    | 8.52  | Action, Adventure, Shounen              | TV     |          | Oct 20, 1999 to ?            | Fall 1999  | Fuji TV, Shueisha                 | Toei Animation | Manga     | 24 min.          | PG-13 - Teens 13 or older       | 95.0   | 31         |
| 5        | Mobile Suit Gundam SEED      | 7.79  | Action, Drama, Military, Sci-Fi, Space  | TV     | 50       | Oct 5, 2002 to Sep 27, 2003  | Fall 2002  | Sotsu, Sony Music Entertainment   | Sunrise        | Original  | 24 min. per ep.  | R - 17+ (violence & profanity)  | 850.0  | 1057       |
| 6        | Mobile Suit Gundam SEED Destiny | 7.22 | Action, Drama, Military, Sci-Fi, Space | TV     | 50       | Oct 9, 2004 to Oct 1, 2005   | Fall 2004  | Sotsu, Sony Music Entertainment   | Sunrise        | Original  | 24 min. per ep.  | R - 17+ (violence & profanity)  | 2687.0 | 1530       |

### Step 1: Identify Entities

Entities are the main "things" represented in your dataset. For this table, the entities could include:

- Anime:
    - Anime_ID (Primary Key)
    - English_name
    - Score
    - Type
    - Episodes
    - Aired
    - Duration
    - Rating
    - Ranked
    - Popularity

- Genre:
    - Genre_ID (Primary Key, auto-generated)
    - Name

- Studio:
    - Studio_ID (Primary Key, auto-generated)
    - Name

- Producer:
    - Producer_ID (Primary Key, auto-generated)
    - Name

- Source:
    - Source_ID (Primary Key, auto-generated)
    - Name

### Step 2: Identify Relationships

Relationships capture how entities interact with one another:

- Anime ↔ Genres:
    - An anime can have multiple genres (e.g., Action, Adventure, Drama, etc.).
    - A genre can belong to multiple animes.
    - Relationship Type: Many-to-Many (N:N)
    - Implemented using a junction table, e.g., Anime_Genres.

- Anime ↔ Studios:
    - An anime is created by one studio.
    - A studio can create multiple animes.
    - Relationship Type: One-to-Many (1:N)
    - Studio_ID becomes a foreign key in the Anime table.

- Anime ↔ Producers:
    - An anime can have multiple producers.
    - A producer can contribute to multiple animes.
    - Relationship Type: Many-to-Many (N:N)
    - Implemented using a junction table, e.g., Anime_Producers.

- Anime ↔ Sources:
    - Each anime is based on one source (e.g., Manga, Original).
    - A source can apply to multiple animes.
    - Relationship Type: One-to-Many (1:N)
    - Source_ID becomes a foreign key in the Anime table.

### Step 3: Apply the Rules of Merise

1st Rule of Merise: For relationships like 1:N, the primary key of the "1 side" becomes a foreign key in the "N side":
- Studio_ID is added as a foreign key in the Anime table.
- Source_ID is added as a foreign key in the Anime table.

2nd Rule of Merise: For N:N relationships, create a junction table to handle the association:
- Anime_Genres:
    - Anime_ID (Foreign Key, from Anime)
    - Genre_ID (Foreign Key, from Genre)
- Anime_Producers:
    - Anime_ID (Foreign Key, from Anime)
    - Producer_ID (Foreign Key, from Producer)

### Step 4: Logical Data Model (MLD)

Using the identified entities and relationships, the MLD would look as follows:

- Anime Table:
    - Anime_ID (PK)
    - English_name
    - Score
    - Type
    - Episodes
    - Aired
    - Duration
    - Rating
    - Ranked
    - Popularity
    - Studio_ID (FK)
    - Source_ID (FK)

- Genre Table:
    - Genre_ID (PK)
    - Name

- Anime_Genres Table (junction table):
    - Anime_ID (FK)
    - Genre_ID (FK)

- Studio Table:
    - Studio_ID (PK)
    - Name

- Producer Table:
    - Producer_ID (PK)
    - Name

- Anime_Producers Table (junction table):
    - Anime_ID (FK)
    - Producer_ID (FK)

- Source Table:
    - Source_ID (PK)
    - Name

Example of Relationships in the MLD:

For the anime "Cowboy Bebop", the tables will be linked as follows:
- Anime table:
    - Contains all information about "Cowboy Bebop" and links to its Studio_ID and Source_ID.
- Anime_Genres table:
    - Links the Anime_ID for "Cowboy Bebop" to its genres (e.g., Action, Adventure).
- Anime_Producers table:
    - Links the Anime_ID for "Cowboy Bebop" to its producers (e.g., Bandai Visual).

## The next script SQL was used to create the tables

```sql
-- Table Studio
CREATE TABLE Studio (
    Studio_ID SERIAL PRIMARY KEY,
    Name VARCHAR(255) NOT NULL
);

-- Table Source
CREATE TABLE Source (
    Source_ID SERIAL PRIMARY KEY,
    Name VARCHAR(255) NOT NULL
);

-- Table Genre
CREATE TABLE Genre (
    Genre_ID SERIAL PRIMARY KEY,
    Name VARCHAR(255) NOT NULL
);

-- Table Producer
CREATE TABLE Producer (
    Producer_ID SERIAL PRIMARY KEY,
    Name VARCHAR(255) NOT NULL
);

-- Table Anime
CREATE TABLE Anime (
    Anime_ID SERIAL PRIMARY KEY,
    English_name VARCHAR(255),
    Score DECIMAL(3, 2),
    Type VARCHAR(50),
    Episodes INT,
    Aired VARCHAR(255),
    Duration VARCHAR(50),
    Rating VARCHAR(255),
    Ranked INT,
    Popularity INT,
    Studio_ID INT REFERENCES Studio(Studio_ID),
    Source_ID INT REFERENCES Source(Source_ID)
);

-- Table Anime_Genres (Relation N:N entre Anime et Genre)
CREATE TABLE Anime_Genres (
    Anime_ID INT REFERENCES Anime(Anime_ID),
    Genre_ID INT REFERENCES Genre(Genre_ID),
    PRIMARY KEY (Anime_ID, Genre_ID)
);

-- Table Anime_Producers (Relation N:N entre Anime et Producer)
CREATE TABLE Anime_Producers (
    Anime_ID INT REFERENCES Anime(Anime_ID),
    Producer_ID INT REFERENCES Producer(Producer_ID),
    PRIMARY KEY (Anime_ID, Producer_ID)
);
```

To populate the db after the creation of the tables the next lines are used.

```sql
-- Insérer des données dans Studio
INSERT INTO Studio (Name) VALUES
('Sunrise'),
('Bones'),
('Toei Animation');

-- Insérer des données dans Source
INSERT INTO Source (Name) VALUES
('Original'),
('Manga');

-- Insérer des données dans Genre
INSERT INTO Genre (Name) VALUES
('Action'),
('Adventure'),
('Drama'),
('Sci-Fi'),
('Space'),
('Shounen');

-- Insérer des données dans Producer
INSERT INTO Producer (Name) VALUES
('Bandai Visual'),
('TV Tokyo'),
('Fuji TV');

-- Insérer des données dans Anime
INSERT INTO Anime (English_name, Score, Type, Episodes, Aired, Duration, Rating, Ranked, Popularity, Studio_ID, Source_ID)
VALUES
('Cowboy Bebop', 8.78, 'TV', 26, 'Apr 3, 1998 to Apr 24, 1999', '24 min. per ep.', 'R - 17+ (violence & profanity)', 28, 39, 1, 1),
('Naruto', 7.91, 'TV', 220, 'Oct 3, 2002 to Feb 8, 2007', '23 min. per ep.', 'PG-13 - Teens 13 or older', 660, 8, 2, 2);

-- Insérer des données dans Anime_Genres
INSERT INTO Anime_Genres (Anime_ID, Genre_ID) VALUES
(1, 1), -- Cowboy Bebop -> Action
(1, 2), -- Cowboy Bebop -> Adventure
(1, 3), -- Cowboy Bebop -> Drama
(1, 4), -- Cowboy Bebop -> Sci-Fi
(2, 1), -- Naruto -> Action
(2, 2), -- Naruto -> Adventure
(2, 6); -- Naruto -> Shounen

-- Insérer des données dans Anime_Producers
INSERT INTO Anime_Producers (Anime_ID, Producer_ID) VALUES
(1, 1), -- Cowboy Bebop -> Bandai Visual
(2, 2); -- Naruto -> TV Tokyo
```

For the second point is necessary to create the database based on the representation

```sql
-- Create Classification Table
CREATE TABLE Classification (
    classification_id SERIAL PRIMARY KEY,
    name_classification VARCHAR(50) NOT NULL
);

-- Create Pokemon Table
CREATE TABLE Pokemon (
    pokedex_number SERIAL PRIMARY KEY,
    name_pokemon VARCHAR(50) NOT NULL,
    percentage_male DECIMAL(5, 2),
    base_total INT,
    height_m DECIMAL(5, 2),
    weight_kg DECIMAL(5, 2),
    generation INT,
    base_happiness INT,
    capture_rate INT,
    base_egg_steps INT,
    experience_growth INT,
    classification_id INT,
    FOREIGN KEY (classification_id) REFERENCES Classification(classification_id)
);

-- Create Stats Table
CREATE TABLE Stats (
    pokedex_number INT PRIMARY KEY,
    hp INT,
    attack INT,
    defense INT,
    speed INT,
    sp_attack INT,
    sp_defense INT,
    FOREIGN KEY (pokedex_number) REFERENCES Pokemon(pokedex_number)
);

-- Create Types Table
CREATE TABLE Types (
    type_id SERIAL PRIMARY KEY,
    name_type VARCHAR(50) NOT NULL
);

-- Create PokemonType Table (junction table)
CREATE TABLE PokemonType (
    pokedex_number INT,
    type_id INT,
    PRIMARY KEY (pokedex_number, type_id),
    FOREIGN KEY (pokedex_number) REFERENCES Pokemon(pokedex_number),
    FOREIGN KEY (type_id) REFERENCES Types(type_id)
);

-- Create Abilities Table
CREATE TABLE Abilities (
    ability_id SERIAL PRIMARY KEY,
    name_ability VARCHAR(50) NOT NULL
);

-- Create PokemonAbility Table (junction table)
CREATE TABLE PokemonAbility (
    pokedex_number INT,
    ability_id INT,
    PRIMARY KEY (pokedex_number, ability_id),
    FOREIGN KEY (pokedex_number) REFERENCES Pokemon(pokedex_number),
    FOREIGN KEY (ability_id) REFERENCES Abilities(ability_id)
);
```

The 1 question pokemon

```sql
SELECT 
    t.name_type AS Type,
    COUNT(pt.pokedex_number) AS Nombre_Pokemon
FROM 
    PokemonType pt
JOIN 
    Types t
ON 
    pt.type_id = t.type_id
GROUP BY 
    t.name_type
ORDER BY 
    Nombre_Pokemon DESC;
```


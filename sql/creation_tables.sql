DROP TABLE IF EXISTS PokemonAbility CASCADE;
DROP TABLE IF EXISTS PokemonType CASCADE;
DROP TABLE IF EXISTS Abilities CASCADE;
DROP TABLE IF EXISTS Types CASCADE;
DROP TABLE IF EXISTS Stats CASCADE;
DROP TABLE IF EXISTS Pokemon CASCADE;
DROP TABLE IF EXISTS Classification CASCADE;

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



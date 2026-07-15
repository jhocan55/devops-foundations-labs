--First request
SELECT 
    t.name_type AS type,
    COUNT(pt.pokedex_number) AS count
FROM 
    Types t
JOIN 
    PokemonType pt ON t.type_id = pt.type_id
GROUP BY 
    t.name_type
ORDER BY 
    count DESC;

--Second request
SELECT 
    name,
    base_total
FROM 
    Pokemon
WHERE 
    base_total > 600
ORDER BY 
    base_total DESC;


--Third request
SELECT 
    t.name_type AS type,
    AVG(p.base_total) AS average_base_total
FROM 
    Pokemon p
JOIN 
    PokemonType pt ON p.pokedex_number = pt.pokedex_number
JOIN 
    Types t ON pt.type_id = t.type_id
GROUP BY 
    t.name_type
ORDER BY 
    average_base_total ASC;

--Fourth request
SELECT 
    p.name AS name,
    p.base_total
FROM 
    Pokemon p
JOIN 
    PokemonAbility pa ON p.pokedex_number = pa.pokedex_number
JOIN 
    Abilities a ON pa.ability_id = a.ability_id
WHERE 
    a.name_ability = 'Overgrow'
ORDER BY 
    p.base_total DESC;

--Fifth request
SELECT 
    p.name AS name,
    t1.name_type AS primary_type,
    t2.name_type AS secondary_type
FROM 
    Pokemon p
LEFT JOIN 
    (SELECT pt.pokedex_number, t.name_type
     FROM PokemonType pt
     JOIN Types t ON pt.type_id = t.type_id
     WHERE pt.type_id = (SELECT MIN(pt2.type_id) 
                         FROM PokemonType pt2 
                         WHERE pt.pokedex_number = pt2.pokedex_number)
    ) t1 ON p.pokedex_number = t1.pokedex_number
LEFT JOIN 
    (SELECT pt.pokedex_number, t.name_type
     FROM PokemonType pt
     JOIN Types t ON pt.type_id = t.type_id
     WHERE pt.type_id = (SELECT MAX(pt2.type_id) 
                         FROM PokemonType pt2 
                         WHERE pt.pokedex_number = pt2.pokedex_number)
       AND pt.type_id != (SELECT MIN(pt3.type_id) 
                          FROM PokemonType pt3 
                          WHERE pt.pokedex_number = pt3.pokedex_number)
    ) t2 ON p.pokedex_number = t2.pokedex_number
ORDER BY 
    p.name;

--Sixth request
SELECT 
    p.name AS name,                    -- Pokemon name
    p.generation,                      -- Which generation the Pokeemon belongs to
    p.base_total AS total_stats        -- Total stats of the Pokemon
FROM 
    Pokemon p
JOIN 
    (SELECT 
        generation,
        AVG(base_total) AS avg_total_stats    -- Calculate average stats per generation
     FROM Pokemon
     GROUP BY generation) gen_avg             -- Subquery to get generation averages
ON 
    p.generation = gen_avg.generation         -- Match Pokemon with its generation average
WHERE 
    p.base_total > gen_avg.avg_total_stats    -- Only show Pokemon above their generation average


--Seventh request
SELECT 
    p.name AS name,
    s.attack,
    t.name_type AS type
FROM 
    Pokemon p
JOIN 
    Stats s ON p.pokedex_number = s.pokedex_number
JOIN 
    PokemonType pt ON p.pokedex_number = pt.pokedex_number
JOIN 
    Types t ON pt.type_id = t.type_id
WHERE 
    t.name_type = 'fire'  
    AND s.attack > 100

--Eighth request
SELECT 
    p.name,
    p.generation,
    p.base_total,
    ROUND(gen_avg.avg_total_stats, 2) as generation_average,
    CASE 
        WHEN p.base_total > gen_avg.avg_total_stats THEN 'Superior ou égal a la moyenne'
        WHEN p.base_total < gen_avg.avg_total_stats THEN 'Inferior ou égal a la moyenne'
        ELSE 'Equal'
    END as comparison_to_average
FROM 
    Pokemon p
JOIN 
    (SELECT 
        generation,
        AVG(base_total) AS avg_total_stats
     FROM Pokemon
     GROUP BY generation) gen_avg
ON 
    p.generation = gen_avg.generation








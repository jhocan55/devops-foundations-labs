#!/bin/bash

echo "1. Affichez le nombre d'attributs par document ainsi que l'attribut name."
command1='jq ".[] | {name, nb_attributs: (length)}" people.json | head -n 12'
echo "Commande : $command1"
result=$(eval $command1)
echo "$result"
nb_attributs=$(echo "$result" | jq -r '.nb_attributs' | head -n 1)
echo "Réponse : Chaque document possède $nb_attributs attributs"
echo -e "\n---------------------------------\n"

echo "2. Combien y a-t-il de valeur \"unknown\" pour l'attribut \"birth_year\" ?"
command2='jq "[.[] | select(.birth_year == \"unknown\")] | length" people.json'
echo "Commande : $command2"
result2=$(eval $command2)
echo "Réponse : Il y a $result2 valeurs \"unknown\" pour l'\"attribut birth_year\""
echo -e "\n---------------------------------\n"

echo "3. Affichez la date de création de chaque personnage et son nom."
command3='jq ".[] | {name, created: (.created | split(\"T\") | .[0])}" people.json | head -n 10'
echo "Commande : $command3"
eval $command3
echo -e "\n---------------------------------\n"

echo "4. Retrouvez toutes les paires d'ids des personnages nés en même temps."
command4='jq "[.[] | select(.birth_year != null) | {id, birth_year}] | group_by(.birth_year) | map(select(length > 1)) | map({birth_year: .[0].birth_year, ids: map(.id)})" people.json'
echo "Commande : $command4"
result4=$(eval $command4)
# Dynamically format the output for the response
formatted_response=$(echo "$result4" | jq -r '.[] | "- \(.birth_year) : \(.ids | join(", "))"')
echo "$result4"
echo "Réponse : Les IDs des personnages ayant la même année de naissance sont :
$formatted_response"
echo -e "\n---------------------------------\n"

echo "5. Renvoyez le numéro du premier film de chaque personnage et son nom."
command5='jq ".[] | {name, first_film: .films[0]}" people.json | head -n 10'
echo "Commande : $command5"
eval $command5
echo -e "\n---------------------------------\n"

echo -e "\n----------------BONUS----------------\n"

echo "6. Supprimez les documents lorsque l'attribut height n'est pas un nombre."
command6='jq "[.[] | select(.height | tonumber? != null)]" people.json > bonus/people_6.json'
echo "Commande : $command6"
eval $command6
echo -e "\n---------------------------------\n"

echo "7. Transformez l'attribut height en nombre."
command7='jq "[.[] | .height |= tonumber]" bonus/people_6.json > bonus/people_7.json'
echo "Commande : $command7"
eval $command7
echo -e "\n---------------------------------\n"

echo "8. Ne renvoyez que les personnages dont la taille est entre 156 et 171."
command8='jq "[.[] | select(.height >= 156 and .height <= 171)]" bonus/people_7.json > bonus/people_8.json'
echo "Commande : $command8"
eval $command8
echo -e "\n---------------------------------\n"

echo "9. Renvoyez le plus petit individu et affichez \"<nom_du_personnage> is <taille> tall\"."
command9='jq -r "min_by(.height) | \"\(.name) is \(.height) tall\"" bonus/people_8.json > bonus/people_9.txt'
echo "Commande : $command9"
eval $command9
echo -e "\n---------------------------------\n"
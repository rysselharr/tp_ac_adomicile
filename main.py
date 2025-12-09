import time
import sys
import os

# Changer le répertoire courant vers celui où se trouve le script. 
# Cela évite les erreurs "file not found" lorsque vous lisez ou écrivez des fichiers.
os.chdir(os.path.dirname(__file__))

#############################################################################################################################
# QUESTION 1 – Lecture du fichier
# Écrire une fonction Python permettant de lire les valeurs entières du fichier valeurs_aleatoires.txt
# La lecture doit se faire à l’aide d’une liste, en convertissant chaque ligne en entier.
#############################################################################################################################

def read_file(file_name):
    # Ouvre le fichier en mode lecture 'r'
    file = open(file_name, 'r')
    values = []   # Liste qui va contenir les entiers du fichier
    for line in file:
        # Convertir chaque ligne en entier et l'ajouter à la liste
        values.append(int(line.strip()))
    file.close()  # Fermer le fichier après lecture
    return values    

#############################################################################################################################
# QUESTION 2 – Comptage des occurrences (Complexité O(n²))
# Écrire une fonction nombre_occurrences(values_list) utilisant :
# - une boucle imbriquée
# - un dictionnaire pour stocker les occurrences
#
# QUESTION 3 – Analyse algorithmique
# - Indiquer le nombre exact d’itérations
# - Déterminer la complexité temporelle en notation O.
# - Intégrer un chronomètre pour mesurer la durée d’exécution
#############################################################################################################################

def nombre_occurrences(values_list):
    iterations = 0
    start_time = time.time()
    occurrences = dict()
    remaining_time = 0

    for i in range(n):
        iterations += 1
        count = 0
        for j in range(n):
            iterations += 1
            if values_list[j] == values_list[i]:
                count += 1
            occurrences[values_list[i]] = count
        
        #               100% --> n
        # elapsed_percentage --> i+1 => elapsed_percentage  = (i + 1) * 100 / n  
        elapsed_percentage   = (i + 1) * 100 / n
        remaining_percentage = 100 - elapsed_percentage 

        current_time = time.time()
        elapsed_time = current_time - start_time

        if elapsed_percentage  > 0:
            #    elapsed_time --> elapsed_percentage 
            #  remaining_time --> remaining_percentage => remaining_time = remaining_percentage * elapsed_time / elapsed_percentage 
            remaining_time = remaining_percentage * elapsed_time / elapsed_percentage 
        
        # Affiche la progression sur une seule ligne en écrasant l'affichage précédent.
        # \r ramène le curseur au début de la ligne, sys.stdout.write écrit le texte sans retour à la ligne,
        # et le formatage affiche le pourcentage, le temps écoulé et le temps restant estimé.
        sys.stdout.write(f"\rProgress: {elapsed_percentage :.2f}%, Elapsed Time: {elapsed_time:.2f}s, RemainingTime: {remaining_time:.2f}s")

        # Force l'affichage immédiat du texte (sinon Python peut attendre avant d'afficher).
        sys.stdout.flush()  

    end_time = time.time()
    print(f"\n⏱ Durée totale du comptage : {end_time - start_time:.5f} secondes")
    print(f"Nombre total d’itérations : {iterations}")
    return occurrences
# fin nombre_occurrences

#############################################################################################################################
# QUESTION 4 – Amélioration du calcul des occurrences (Complexité O(n))
# Écrire une fonction nombre_occurrences_ameliore(values_list)
# Objectif : réduire la complexité de O(n²) → O(n)
#############################################################################################################################

def nombre_occurrences_ameliore(values_list):
    iterations = 0
    start_time = time.time()
    occurrences = dict()
    
    # Parcourt la liste une seule fois - O(n)
    for value in values_list:
        iterations += 1
        if value in occurrences:
            occurrences[value] += 1
        else:
            occurrences[value] = 1
    
    end_time = time.time()
    
    # Affichage des résultats
    print(f"\n COMPTAGE AMÉLIORÉ TERMINÉ")
    print(f"Durée : {end_time - start_time:.5f} secondes")
    print(f" Nombre d'itérations : {iterations}")
    print(f" Complexité : O(n) = O({len(values_list)})")
    print(f" Valeurs uniques trouvées : {len(occurrences)}")
    
    return occurrences


#############################################################################################################################
# QUESTION 5 – Tri par sélection (Selection Sort)
# Écrire une fonction selection_sort() qui :
# - trie les éléments en ordre croissant
# - indique le nombre exact d’itérations
# - affiche la complexité 
# - intègre un chronomètre
#############################################################################################################################


def selection_sort(liste):
    
    n = len(liste)
    nombre_iterations = 0

    # 1. Démarrer le chronomètre
    debut_chrono = time.time()

    
    for i in range(n):
        # Trouver l'élément minimum restant (dans la sous-liste non triée)
        indice_min = i
        
        # Parcourir la sous-liste non triée (de i+1 à la fin)
        for j in range(i + 1, n):
            nombre_iterations += 1  # Compter chaque comparaison comme une itération
            if liste[j] < liste[indice_min]:
                indice_min = j
        
        # Échanger l'élément minimum trouvé avec l'élément actuel (liste[i])
        # pour le placer dans la partie triée
        liste[i], liste[indice_min] = liste[indice_min], liste[i]
    
    # 2. Arrêter le chronomètre
    fin_chrono = time.time()
    temps_ecoule = fin_chrono - debut_chrono

    # 3. Afficher les résultats
    print(f"--- 📊 Résultat du Tri par sélection ---")
    print(f"Liste triée : {liste}")
    print(f"Nombre total d'itérations (comparaisons) : {nombre_iterations}")
    print(f"Temps écoulé : {temps_ecoule:.6f} secondes")
    
    return liste, nombre_iterations, temps_ecoule


#############################################################################################################################
# QUESTION 6 – Tri par fusion (Merge Sort)
# Écrire une fonction merge_sort(tab) qui :
# - trie les éléments en ordre croissant
# - compte le nombre d’itérations
# - affiche la complexité : O(n log n)
# - intègre un chronomètre
#############################################################################################################################

def merge_sort(tab):
    # Variable pour compter les itérations
    iterations = 0
    
    # Fonction pour fusionner deux sous-tableaux triés
    def fusion(gauche, droite):
        nonlocal iterations
        resultat = []
        i = j = 0
        
        # Fusionner tant qu'il reste des éléments dans les deux tableaux
        while i < len(gauche) and j < len(droite):
            iterations += 1  # Compter une comparaison
            if gauche[i] <= droite[j]:
                resultat.append(gauche[i])
                i += 1
            else:
                resultat.append(droite[j])
                j += 1
        
        # Ajouter les éléments restants
        resultat.extend(gauche[i:])
        resultat.extend(droite[j:])
        
        return resultat
    
    # Fonction récursive principale
    def tri_fusion_recursif(arr):
        if len(arr) <= 1:
            return arr
        
        # Diviser le tableau en deux moitiés
        milieu = len(arr) // 2
        gauche = tri_fusion_recursif(arr[:milieu])
        droite = tri_fusion_recursif(arr[milieu:])
        
        # Fusionner les deux moitiés triées
        return fusion(gauche, droite)
    
    # Démarrer le chronomètre
    debut = time.time()
    
    # Faire une copie pour ne pas modifier l'original
    tableau_trie = tri_fusion_recursif(tab.copy())
    
    # Arrêter le chronomètre
    fin = time.time()
    temps_ecoule = fin - debut
    
    # Afficher les résultats
    print(f"\n--- 📊 Résultat du Tri par fusion ---")
    print(f"Nombre d'itérations (comparaisons) : {iterations}")
    print(f"Temps écoulé : {temps_ecoule:.6f} secondes")
    print(f"Complexité temporelle : O(n log n)")
    print(f"10 premiers éléments triés : {tableau_trie[:10]}")
    
    return tableau_trie, iterations, temps_ecoule


#############################################################################################################################
# QUESTION 7 – Sauvegarde du tableau trié
# Écrire une fonction write_to_file(tab) qui enregistre les valeurs triées dans 
# un fichier nommé valeurs_aleatoires_tries.txt
#############################################################################################################################

def write_to_file(tab):
    # Ouvrir le fichier en mode écriture
    file = open('valeurs_aleatoires_tries.txt', 'w')
    
    # Écrire chaque valeur du tableau
    for valeur in tab:
        file.write(str(valeur) + '\n')
    
    # Fermer le fichier
    file.close()
    
    print(f"\n✅ Fichier 'valeurs_aleatoires_tries.txt' créé")
    print(f"📊 {len(tab)} valeurs sauvegardées")


#############################################################################################################################
# Début du script principal
#############################################################################################################################

# 1. Lecture du fichier
valeurs_aleatoires_list = read_file('valeurs_aleatoires.txt')
list_length = len(valeurs_aleatoires_list)
n = len(valeurs_aleatoires_list) # n est utilisé dans nombre_occurrences

print('Valeurs lues :', valeurs_aleatoires_list[:10], '...')
print('Longueur de la liste (n) :', n)

# 2. & 3. Comptage des occurrences (O(n²))
print("\n    Comptage O(n²)    ")
occurrences_on2 = nombre_occurrences(valeurs_aleatoires_list)
# print("Occurrences (O(n²)) :", occurrences_on2)

# 4. Comptage des occurrences amélioré (O(n))
print("\n=== Comptage O(n) ===")
occurrences_on = nombre_occurrences_ameliore(valeurs_aleatoires_list)

# 5. Tri par sélection (Selection Sort)
print("\n=== Tri par sélection ===")
sorted_selection = selection_sort(valeurs_aleatoires_list.copy())

# 6. Tri par fusion (Merge Sort)
print("\n=== Tri par fusion ===")
sorted_merge = merge_sort(valeurs_aleatoires_list)

# 7. Sauvegarde du tableau trié
print("\n=== Sauvegarde ===")
write_to_file(sorted_merge[0])






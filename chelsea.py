import numpy as np    
import matplotlib.pyplot as plt  
# Une seule fois dans une notebook 
# Une seule fois dans une notebook 
# Définition de la fonction mathématique f(x) = x² - 50 
def f(x): 
   return x**2 - 50 
# Création de 100 valeurs régulièrement réparties entre 7 et 8 
x = np.linspace(7, 8, 100) 
# Calcul des valeurs de la fonction pour chaque valeur de x 
y = f(x) 
# Création d'une nouvelle figure pour le graphique 
plt.figure()
# Tracé de la courbe de la fonction 
plt.plot(x, y, label="f(x) = x² - 50") 
# Tracé de la droite horizontale correspondant à f(x) = 0 
plt.axhline(y=0, color="red", label="f(x) = 0") 
# Affichage des points correspondant aux valeurs x = 7 et x = 8 
plt.scatter([7, 8], [f(7), f(8)], color="orange") 
# Ajout d'une annotation pour préciser la valeur de f(7) 
plt.annotate("f(7) = -1", (7, -1)) 
# Ajout d'une annotation pour préciser la valeur de f(8) 
plt.annotate("f(8) = 14", (8, 14)) 
# Identification de l'axe horizontal 
plt.xlabel("Valeurs de x") 
# Identification de l'axe vertical 
plt.ylabel("Valeurs de f(x)") 
# Ajout du titre du graphique 
plt.title("Changement de signe entre 7 et 8") 
# Affichage du quadrillage pour faciliter la lecture 
plt.grid() 
# Affichage de la légende 
plt.legend() 


# 📚 Module Biblio - Gestion de Bibliothèque Odoo 17

[![Odoo](https://img.shields.io/badge/Odoo-17.0-714B67?style=flat-square&logo=odoo)](https://www.odoo.com)
[![License](https://img.shields.io/badge/License-LGPL--3-blue?style=flat-square)](LICENSE)

> Module complet de gestion de bibliothèque pour Odoo 17 permettant de gérer une collection de livres avec auteurs, éditeurs, états et rapports.

---

## 📋 Table des Matières

- [Vue d'ensemble](#vue-densemble)
- [Fonctionnalités](#fonctionnalités)
- [Structure du Module](#structure-du-module)
- [Installation](#installation)
- [Utilisation](#utilisation)
- [Vues Disponibles](#vues-disponibles)
- [Rapports](#rapports)
- [Sécurité](#sécurité)
- [Données de Démonstration](#données-de-démonstration)
- [Auteur](#auteur)

---

## 🎯 Vue d'ensemble

Le module **Biblio** est une solution complète de gestion de bibliothèque développée pour Odoo 17. Il permet de gérer efficacement une collection de livres avec toutes les informations nécessaires : auteurs, éditeurs, dates de publication, états, prix, et bien plus.

### Objectifs du module

- Centraliser la gestion d'une collection de livres
- Suivre l'état des livres (disponible, emprunté, perdu)
- Gérer les relations avec les auteurs et éditeurs
- Générer des rapports PDF détaillés
- Fournir des vues multiples (liste, formulaire, kanban, graphique, calendrier)

---

## ✨ Fonctionnalités

### 📖 Gestion des Livres

- **Informations complètes** :
  - Titre et titre court
  - Auteurs (relation Many2many)
  - Éditeur (relation Many2one)
  - Date de sortie et date de mise à jour
  - Nombre de pages
  - Note de lecteurs
  - Prix de vente et coût
  - Description HTML
  - Couverture du livre (image)
  - État : Disponible, Emprunté, Perdu

- **Champs calculés** :
  - Nombre de jours depuis la date de sortie (calculé automatiquement)

### 👥 Gestion des Auteurs et Éditeurs

- Relation avec `res.partner` pour les auteurs (Many2many)
- Relation avec `res.partner` pour les éditeurs (Many2one)
- Affichage avec widgets tags pour les auteurs

### 📊 Vues Multiples

- **Vue Liste (Tree)** : Affichage tabulaire avec tous les champs principaux
- **Vue Formulaire (Form)** : Formulaire détaillé avec onglets
- **Vue Kanban** : Cartes visuelles groupées par état
- **Vue Graphique (Graph)** : Graphiques statistiques
- **Vue Calendrier (Calendar)** : Visualisation par dates

### 🔍 Recherche Avancée

- Recherche par titre, titre court, auteur, éditeur
- Filtres rapides : Disponible, Emprunté, Perdu, Épuisé
- Groupement par : État, Éditeur, Date de sortie

### 📄 Rapports PDF

- Génération de rapports PDF détaillés pour chaque livre
- Inclut toutes les informations : titre, auteurs, éditeur, dates, prix, description
- Bouton d'impression directement dans la vue formulaire

### 💬 Communication

- Intégration du Chatter Odoo pour les messages et notes
- Système d'activités pour le suivi des tâches
- Notifications par email

---

## 🏗️ Structure du Module

```
biblio/
├── __init__.py
├── __manifest__.py
├── README.md
├── models/
│   ├── __init__.py
│   ├── bibilo_book.py          # Modèle principal biblio.book
│   └── res_partner.py          # Extensions res.partner
├── views/
│   └── biblio_book.views.xml   # Toutes les vues (tree, form, kanban, graph, calendar, search)
├── reports/
│   ├── __init__.py
│   ├── biblio_book_report.py   # Modèle de rapport Python
│   └── biblio_book_report.xml  # Action et template QWeb du rapport
├── security/
│   ├── biblio_security.xml     # Groupes et règles de sécurité
│   └── ir.model.access.csv     # Droits d'accès
└── demo/
    └── biblio_demo_data.xml     # Données de démonstration
```

---

## 🚀 Installation

### Prérequis

- **Odoo** : 17.0
- **Dépendances** : `base`, `mail`, `web`
- **Python** : 3.11+

### Étapes d'installation

1. **Copier le module** dans votre répertoire d'addons :
   ```bash
   cp -r biblio/ /path/to/odoo/addons/
   ```

2. **Redémarrer le serveur Odoo** :
   ```bash
   ./odoo-bin -d votre_base_de_donnees
   ```

3. **Installer le module** :
   - Aller dans **Applications**
   - Activer le mode développeur
   - Rechercher "Biblio" ou "Library"
   - Cliquer sur **Installer**

4. **Charger les données de démonstration** (optionnel) :
   - Lors de l'installation, cocher "Load Demo Data"
   - Ou mettre à jour le module avec les données demo

---

## 📖 Utilisation

### Accéder au Module

1. Aller dans le menu **Library** > **Books**
2. Vous verrez la liste des livres avec la vue par défaut

### Créer un Nouveau Livre

1. Cliquer sur **Créer**
2. Remplir les informations :
   - **Title** : Titre complet du livre (obligatoire)
   - **Short Title** : Titre court (obligatoire)
   - **Authors** : Sélectionner un ou plusieurs auteurs (partenaires)
   - **Publisher** : Sélectionner l'éditeur
   - **Release Date** : Date de publication
   - **Updated Date** : Date de dernière mise à jour
   - **State** : État du livre (Disponible, Emprunté, Perdu)
   - **Pages** : Nombre de pages
   - **Rating** : Note moyenne des lecteurs
   - **Retail Price** : Prix de vente
   - **Description** : Description HTML du livre
   - **Cover** : Image de couverture

3. Le champ **Nombre de jours depuis la date de sortie** est calculé automatiquement

### Gérer les Auteurs et Éditeurs

Les auteurs et éditeurs sont des **Partenaires** (`res.partner`) :

1. Créer des partenaires dans **Contacts**
2. Les sélectionner lors de la création/édition d'un livre
3. Un partenaire peut être à la fois auteur et éditeur

### Changer de Vue

- **Liste** : Vue tabulaire classique
- **Kanban** : Cartes visuelles groupées par état
- **Graphique** : Graphiques statistiques
- **Calendrier** : Visualisation par dates de sortie/mise à jour

### Générer un Rapport

1. Ouvrir un livre en vue formulaire
2. Cliquer sur le bouton **Book Report** (icône PDF) en haut à droite
3. Le rapport PDF sera généré avec toutes les informations

---

## 👁️ Vues Disponibles

### Vue Liste (Tree)

Affiche :
- Titre
- Auteurs (tags)
- Date de sortie
- Date de mise à jour
- Éditeur
- État (avec badges colorés)
- Nombre de jours
- Prix
- Pages
- Note

### Vue Formulaire (Form)

- **En-tête** : Titre et titre court
- **Boutons** : Rapport PDF, Archive
- **Onglet Principal** :
  - Informations générales (auteurs, éditeur, dates)
  - Informations détaillées (état, pages, prix, note)
- **Onglet Description** : Description HTML
- **Onglet Cover** : Image de couverture
- **Chatter** : Messages, activités, suiveurs

### Vue Kanban

- Cartes groupées par état (Disponible, Emprunté, Perdu)
- Affichage : Titre, auteurs, éditeur, prix, pages, note, couverture
- Badges colorés pour l'état
- Menu déroulant pour actions rapides

### Vue Graphique

- Graphique par titre
- Mesure par date de sortie
- Visualisation statistique des données

### Vue Calendrier

- Visualisation entre date de sortie et date de mise à jour
- Couleur par éditeur
- Affichage du titre et de l'état

### Vue Recherche

- Recherche par : titre, titre court, auteur, éditeur
- Filtres : Disponible, Emprunté, Perdu, Épuisé, Archivé
- Groupement : État, Éditeur, Date de sortie

---

## 📄 Rapports

### Rapport PDF du Livre

Le module génère un rapport PDF complet incluant :

- **Informations principales** :
  - Titre et titre court
  - Auteurs (liste complète)
  - Éditeur
  - État

- **Informations détaillées** :
  - Date de sortie
  - Date de mise à jour
  - Nombre de jours depuis la sortie
  - Nombre de pages
  - Note des lecteurs
  - Prix de vente

- **Description** : Description HTML complète (si disponible)

- **Informations additionnelles** :
  - Épuisé (Oui/Non)
  - Actif (Oui/Non)

**Accès** : Bouton "Book Report" dans la vue formulaire

---

## 🔐 Sécurité

### Groupes d'Utilisateurs

Le module définit deux groupes de sécurité :

1. **Biblio User** (`group_biblio_user`)
   - Accès en lecture seule aux livres
   - Peut consulter les livres et gérer ses propres emprunts

2. **Biblio Manager** (`group_biblio_manager`)
   - Accès complet (lecture, écriture, création, suppression)
   - Peut gérer tous les aspects de la bibliothèque
   - Hérite automatiquement des droits du groupe User

### Droits d'Accès

- **User** : Lecture seule
- **Manager** : CRUD complet (Create, Read, Update, Delete)

### Règles d'Enregistrement

- **User** : Peut voir tous les livres (lecture seule)
- **Manager** : Accès complet à tous les livres

---

## 🎭 Données de Démonstration

Le module inclut des données de démonstration complètes :

### Auteurs (5)
- Victor Hugo
- Jules Verne
- Albert Camus
- Marcel Proust
- Gustave Flaubert

### Éditeurs (3)
- Éditions Gallimard
- Éditions Hachette
- Éditions Flammarion

### Livres (8)
1. **Les Misérables** - Victor Hugo (Disponible)
2. **Vingt mille lieues sous les mers** - Jules Verne (Emprunté)
3. **L'Étranger** - Albert Camus (Disponible)
4. **À la recherche du temps perdu** - Marcel Proust (Disponible)
5. **Madame Bovary** - Gustave Flaubert (Perdu)
6. **Le Tour du monde en quatre-vingts jours** - Jules Verne (Disponible)
7. **Notre-Dame de Paris** - Victor Hugo (Emprunté)
8. **La Peste** - Albert Camus (Disponible)

Tous les livres incluent :
- Dates historiques réalistes
- Prix et coûts
- Nombre de pages
- Notes de lecteurs
- Descriptions complètes

---

## 🛠️ Développement

### Modèle Principal

```python
class BiblioBook(models.Model):
    _name = 'biblio.book'
    _description = "Book Management"
    _inherit = ['mail.thread', 'mail.activity.mixin']
```

### Champs Calculés

Le champ `nbr_jours` calcule automatiquement le nombre de jours entre `date_release` et `date_updated` :

```python
@api.depends('date_release', 'date_updated')
def _compute_nbr_jours(self):
    # Calcul automatique
```

### Méthodes Utilitaires

- `get_author_names()` : Retourne les noms des auteurs sous forme de chaîne pour les rapports

---

## 📝 Notes Techniques

### Dépendances

- `base` : Module de base Odoo
- `mail` : Pour le chatter et les activités
- `web` : Pour les rapports QWeb

### Compatibilité

- **Odoo Version** : 17.0
- **Python** : 3.11+
- **PostgreSQL** : 12+

### Limitations

- Les auteurs et éditeurs doivent être créés comme partenaires (`res.partner`) avant d'être utilisés
- Le calcul `nbr_jours` nécessite que `date_release` et `date_updated` soient renseignées

---

## 👤 Auteur

**Silue**

---

## 📜 Licence

Ce module est sous licence **LGPL-3**.

---

## 🤝 Contribution

Les contributions sont les bienvenues ! N'hésitez pas à :
- Signaler des bugs
- Proposer des améliorations
- Soumettre des pull requests

---

## 📞 Support

Pour toute question ou problème :
1. Vérifier la documentation Odoo
2. Consulter les logs Odoo pour les erreurs
3. Vérifier que toutes les dépendances sont installées

---

**Version** : 17.0.1.0.0  
**Dernière mise à jour** : 2024


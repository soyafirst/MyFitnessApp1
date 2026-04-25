# database.py

PLATS = [
    # --- PETITS-DÉJEUNERS ---
    {
        "nom": "Skyr Gourmand Framboise",
        "type": "Petit-déj",
        "cal": 320,
        "macros": {"P": 25, "G": 35, "L": 5},
        "portions": {"Skyr": "250g", "Framboises": "100g", "Muesli": "40g", "Beurre cacahuète": "10g"},
        "recette": ["Mélanger le skyr et les fruits.", "Ajouter le muesli et le beurre de cacahuète."]
    },
    {
        "nom": "Omelette Avocat & Toast",
        "type": "Petit-déj",
        "cal": 450,
        "macros": {"P": 22, "G": 30, "L": 25},
        "portions": {"Oeufs": "3", "Avocat": "0.5", "Pain complet": "2 tranches"},
        "recette": ["Cuire l'omelette baveuse.", "Toaster le pain et écraser l'avocat dessus."]
    },
    {
        "nom": "Pancakes Protéinés Banane",
        "type": "Petit-déj",
        "cal": 410,
        "macros": {"P": 30, "G": 45, "L": 8},
        "portions": {"Banane": "1", "Oeufs": "2", "Flocons d'avoine": "40g", "Whey (optionnel)": "15g"},
        "recette": ["Mixer tous les ingrédients.", "Cuire à la poêle avec un peu d'huile."]
    },
    {
        "nom": "Porridge Chocolat Noisette",
        "type": "Petit-déj",
        "cal": 380,
        "macros": {"P": 18, "G": 50, "L": 12},
        "portions": {"Avoine": "50g", "Lait d'amande": "200ml", "Chocolat noir": "2 carrés", "Noisettes": "10g"},
        "recette": ["Chauffer l'avoine et le lait.", "Ajouter le chocolat à la fin pour qu'il fonde."]
    },

    # --- DÉJEUNERS ---
    {
        "nom": "Poulet au Curry et Riz Basmati",
        "type": "Déjeuner",
        "cal": 550,
        "macros": {"P": 40, "G": 55, "L": 12},
        "portions": {"Poulet": "150g", "Riz cru": "70g", "Crème légère": "30ml", "Brocoli": "150g"},
        "recette": ["Cuire le riz.", "Dorer le poulet avec le curry.", "Ajouter la crème et les brocolis."]
    },
    {
        "nom": "Steak de Boeuf & Patate Douce",
        "type": "Déjeuner",
        "cal": 580,
        "macros": {"P": 38, "G": 50, "L": 15},
        "portions": {"Steak 5%": "150g", "Patate douce": "200g", "Haricots verts": "150g"},
        "recette": ["Rôtir la patate douce en cubes.", "Griller le steak à votre convenance."]
    },
    {
        "nom": "Bowl Quinoa et Pois Chiches",
        "type": "Déjeuner",
        "cal": 520,
        "macros": {"P": 20, "G": 70, "L": 15},
        "portions": {"Quinoa": "80g", "Pois chiches": "100g", "Féta": "30g", "Concombre": "0.5"},
        "recette": ["Cuire le quinoa.", "Mélanger le tout avec un filet d'huile d'olive."]
    },
    {
        "nom": "Dinde, Quinoa et Épinards",
        "type": "Déjeuner",
        "cal": 490,
        "macros": {"P": 35, "G": 45, "L": 10},
        "portions": {"Escalope dinde": "150g", "Quinoa": "60g", "Épinards frais": "200g"},
        "recette": ["Saisir la dinde.", "Cuire le quinoa et faire tomber les épinards à la poêle."]
    },

    # --- DÎNERS ---
    {
        "nom": "Saumon Rôti et Asperges",
        "type": "Dîner",
        "cal": 600,
        "macros": {"P": 35, "G": 40, "L": 28},
        "portions": {"Pavé de saumon": "150g", "Pommes de terre": "150g", "Asperges": "100g"},
        "recette": ["Tout mettre au four avec un filet d'huile 20 min à 180°C."]
    },
    {
        "nom": "Pâtes Complètes à la Bolognaise",
        "type": "Dîner",
        "cal": 650,
        "macros": {"P": 35, "G": 75, "L": 15},
        "portions": {"Pâtes": "80g", "Boeuf haché 5%": "120g", "Sauce tomate": "100ml"},
        "recette": ["Cuire les pâtes.", "Faire revenir la viande et la sauce.", "Mélanger."]
    },
    {
        "nom": "Cabillaud au Citron et Riz Sauvage",
        "type": "Dîner",
        "cal": 450,
        "macros": {"P": 30, "G": 60, "L": 5},
        "portions": {"Cabillaud": "180g", "Riz sauvage": "70g", "Courgettes": "1"},
        "recette": ["Cuire le poisson à la vapeur.", "Servir avec le riz et les courgettes poêlées."]
    },
    {
        "nom": "Wrap Poulet Crudités",
        "type": "Dîner",
        "cal": 480,
        "macros": {"P": 32, "G": 40, "L": 18},
        "portions": {"Galette blé entier": "1", "Poulet grillé": "120g", "Houmous": "30g", "Salade/Tomate": "un peu"},
        "recette": ["Tartiner le wrap d'houmous.", "Garnir et rouler."]
    }
]

MACHINES = ["Presse à cuisses", "Dips", "Tirage vertical", "Développé assis", "Leg Extension", "Rowing Machine"]
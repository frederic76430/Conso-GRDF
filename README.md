# Conso GRDF

Intégration Home Assistant qui lit la consommation de gaz de votre compteur **Gazpar**
sur votre espace client GRDF (monespace.grdf.fr) et l'expose en **capteurs**.

Elle utilise la bibliothèque [pygazpar](https://github.com/ssenart/PyGazpar), la même que
l'add-on [gazpar2haws](https://github.com/ssenart/gazpar2haws), et écrit ses propres
statistiques pour le tableau Énergie (`conso_grdf:gaz_*`, volume, énergie et coûts) en reprenant
l'historique de gazpar2haws : vous pouvez remplacer l'add-on sans perdre l'historique.

> GRDF publie les relevés avec un à plusieurs jours de retard. Il n'y a pas de temps réel.

## Installation

1. HACS → ⋮ → **Dépôts personnalisés** → `https://github.com/frederic76430/conso-grdf`, type **Intégration**.
2. Installez **Conso GRDF**, puis redémarrez Home Assistant.
3. Paramètres → Appareils et services → **Ajouter une intégration** → *Conso GRDF*.
4. Saisissez l'e-mail et le mot de passe de votre espace client GRDF.

## Options

- **Relevés GRDF** : *informatifs* (quotidiens, conseillé) ou *publiés* si les informatifs sont vides.
- **Statistiques du tableau Énergie** : écrit, un point par jour à minuit :
  - `conso_grdf:gaz_volume` (m³) et `conso_grdf:gaz_energy` (kWh) ;
  - avec les coûts : `conso_grdf:gaz_total_cost` (EUR), et le détail `conso_grdf:gaz_consumption_cost`,
    `_subscription_cost`, `_transport_cost`, `_energy_taxes_cost`.
- **Nom d'appareil gazpar2haws** : le `name` de votre configuration gazpar2haws (`gazpar2haws` par défaut),
  pour reprendre son historique et ses tarifs.
- **Coûts** et tarifs (TTC, recopiés de la facture) :
  - **Prix du kWh** : à 0, tous les tarifs sont retrouvés dans les coûts déjà enregistrés par gazpar2haws ;
  - **Taxes par kWh** en plus du prix, **transport par jour** (souvent 0), **abonnement par mois** ;
  - **Tarif valable depuis le** : les coûts sont recalculés à partir de cette date. Sans date, un nouveau
    prix ne compte que pour les jours écrits ensuite.

## Capteurs

| Capteur | Contenu |
|---|---|
| Énergie jour / Volume jour | dernier jour publié (attributs `date`, `temperature`, `coef`) |
| Énergie / Volume mois, mois dernier, année | sommes des jours publiés |
| Index compteur | index de fin du dernier jour publié, en m³ |
| Température du jour | température GRDF du dernier jour publié |
| Tarif gaz | prix + taxes utilisés pour les coûts (détail et part fixe par mois en attributs) |
| Dernière lecture | date de la dernière lecture réussie |

## Tableau Énergie

1. Dans les options, cochez **Statistiques du tableau Énergie** (et les coûts si vous les voulez).
2. Le lendemain : **Paramètres → Tableaux de bord → Énergie → Consommation de gaz** → ajoutez
   **`conso_grdf:gaz_energy`** (ou `conso_grdf:gaz_volume` pour un suivi en m³).
3. Pour le coût, choisissez **Utiliser une entité de suivi des coûts totaux** → **`conso_grdf:gaz_total_cost`**.

> Home Assistant **grise** « Utiliser un prix statique » et « Utiliser une entité avec le prix actuel »
> pour une statistique externe comme `conso_grdf:gaz_energy` : le coût passe donc forcément par
> `conso_grdf:gaz_total_cost` (qui comprend l'abonnement, réparti par jour).

## Remplacer gazpar2haws

1. Relevez le `name` de l'appareil dans la configuration de gazpar2haws.
2. **Arrêtez** gazpar2haws.
3. Dans les options de Conso GRDF : cochez les statistiques (et les coûts), saisissez ce nom ;
   laissez le prix du kWh à 0 pour reprendre ses tarifs.
4. À la première activation, l'historique de gazpar2haws (`sensor.<nom>_volume`, `_energy` et les `_cost`)
   est **recopié une fois** dans `conso_grdf:gaz_*`, puis les nouveaux jours s'ajoutent à la suite.
   Les statistiques de gazpar2haws ne sont pas modifiées.
5. **Important** : dans le tableau Énergie, remplacez la source gaz `sensor.<nom>_energy` par
   **`conso_grdf:gaz_energy`** et le coût par **`conso_grdf:gaz_total_cost`** (voir ci-dessus).
   L'ancienne source n'avance plus une fois gazpar2haws arrêté.
6. Vérifiez le lendemain, puis désinstallez gazpar2haws.

## Connexions à GRDF

Relecture à 8 h, 12 h, 17 h et 21 h (minute tirée au hasard), **seulement si des données manquent** ;
les données sont gardées sur disque (aucune connexion au redémarrage si tout est à jour).

## Dépannage

Pour un ticket, joignez les **diagnostics** : **Paramètres → Appareils et services → Conso GRDF → ⋮ →
Télécharger les diagnostics**. E-mail, mot de passe et numéro de PCE y sont masqués ; ils contiennent les
options, les tarifs utilisés et la période des relevés reçus.

## Historique des versions

- **0.3.1** — README et texte des options à jour : statistiques `conso_grdf:gaz_*` (et non plus
  `sensor.<nom>_*`), coûts, marche à suivre dans le tableau Énergie ; diagnostics téléchargeables ;
  tests réparés.
- **0.3.0** — statistiques externes `conso_grdf:gaz_*` avec reprise de l'historique gazpar2haws, coûts
  (tarifs saisis ou repris de gazpar2haws, recalcul depuis une date).

## Licence

MIT

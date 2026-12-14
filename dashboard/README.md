# Électro Calavi · Tableau de bord des ventes

Tableau de bord des ventes d'une enseigne d'électroménager fictive au Bénin (3 boutiques à Cotonou, Abomey-Calavi et Porto-Novo, plus la vente en ligne par WhatsApp).

**Projet de démonstration : toutes les données sont fictives**, générées dans le navigateur (environ 16 000 ventes de décembre 2024 à décembre 2026, en FCFA).

## Fonctionnalités

- Filtres : période (7 jours, 30 jours, 90 jours, cette année, 12 mois), boutique, catégorie
- Indicateurs clés avec comparaison à la période précédente : chiffre d'affaires, marge brute, nombre de ventes, panier moyen, articles vendus, part Mobile Money, part de la vente en ligne
- Courbe du chiffre d'affaires (total ou par boutique) avec infobulles
- Répartition par catégorie (cliquable), moyens de paiement (espèces, MTN Mobile Money, Moov Money, carte)
- Carte de chaleur de l'affluence par jour et par heure
- Objectifs mensuels par boutique avec projection de fin de mois
- Meilleures ventes, classement des vendeurs, alertes de stock avec quantités à commander
- Journal des ventes avec recherche et export CSV
- Mode clair / sombre, adapté au mobile

## Technique

Un seul fichier `index.html` : HTML, CSS et JavaScript, sans bibliothèque. Les graphiques sont dessinés en SVG.
Les données sont produites par un générateur pseudo-aléatoire à graine fixe (les chiffres sont donc identiques à chaque visite), avec des effets réalistes : saisons (chaleur de février à avril pour la climatisation et le froid), fêtes de fin d'année, CAN 2025 et Coupe du monde 2026 pour les téléviseurs, jours de paie, fermetures les jours fériés.

---
Projet réalisé par CARENA Josmerry Oswald.

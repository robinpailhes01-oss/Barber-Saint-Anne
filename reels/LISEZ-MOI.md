# Réels Instagram — essais de montage

Quatre essais montés le 24 décembre 2026, trois autres le 26, à partir du dossier Drive « À MONTER » du salon
(213 rushs : plans du salon du 23/12, un avant/après, plans DJI du 16/09).
Gabarit repris du compte : voir `docs/instagram-analyse.md`.

| Fichier | Durée | Contenu | Rushs |
|---|---|---|---|
| `01-avant-apres` | 9 s | « AVANT » puis « APRÈS », un client | AVANT / APRÈS, Client 1 |
| `02-ambiance` | 18 s | Enseigne, cape, fauteuil, tondeuses, sirops, boisson, salon | PLANS OCTOBRE 26, 9:16 |
| `03-soin` | 20 s | Vapeur, shampoing, masque, massage, parfum | PLANS OCTOBRE 26, 9:16 |
| `04-coupe` | 18,5 s | Tondeuse, ciseaux, coiffage, résultat, sourire | PLANS SALON 23/12 |
| `05-barbe` | 14 s | Taille de barbe, 6 plans, sans texte ni logo | PLANS OCTOBRE 26, 9:16 |
| `06-barbe-enseigne` | 14 s | Autre client, barbe, fin sur l'enseigne lumineuse | PLANS SALON 23/12 |
| `07-coupe-un-client` | 14 s | Coupe et coiffage, barbier tatoué | PLANS SALON 23/12 |

Les 05, 06 et 07 reprennent le rythme d'un réel de John Barber (14/08/2026, instagram.com/p/DcA41U8O7UO) :
mêmes durées de plans, gestes en gros plan, ni texte ni logo. Images de Sainte-Anne uniquement.
Ils sont muets ; les fichiers `-musique-maquette` portent l'audio de John Barber, pour montrer
à Lucas seulement, pas pour publier.

Son des 01 à 04 : l'ambiance d'origine des rushs, baissée. Pas de musique : elle se choisit dans
Instagram au moment de publier. Les plans tombent sur des demi-secondes pour s'y caler.

## Refaire ou modifier un montage

Chaque montage est une liste de plans dans `montages/*.json` (rush, seconde de départ,
durée, textes). Les vidéos ne sont pas dans le dépôt (trop lourdes) : il faut d'abord
retélécharger les rushs du Drive dans un dossier.

    ./rendre.sh <dossier des rushs> <dossier de travail> 02-ambiance

- `textes.js` fabrique les titres (police Archivo du site, logo blanc).
- `monter.py` découpe, recadre en 1080 × 1920, convertit les couleurs des vidéos iPhone
  (HDR), pose les titres et l'assombrissement de fin.

## Légendes proposées (au format du compte)

**01** — Avant, après. La différence se joue dans les détails 💈
📍 Montpellier Centre · 📅 Réservez votre créneau sur Planity (lien en bio)
#sainteannebarber #montpellier #barbershop #barbiermontpellier

**02** — Ici, on prend le temps. Un fauteuil, une boisson, et on s'occupe du reste 🔥
📍 10 rue Ranchin, Montpellier · 📅 Réservez sur Planity (lien en bio)
#sainteannebarber #montpellier #montpelliercentre #écusson

**03** — Vapeur, soin, massage : un vrai moment pour vous 💈
📍 Montpellier Centre · 📅 Réservez votre moment sur Planity (lien en bio)
#sainteannebarber #montpellier #barbiermontpellier #momentpoursoi

**04** — Style et précision, du premier coup de tondeuse à la dernière retouche ✂️
📍 Montpellier, quartier Sainte-Anne · 📅 Réservez votre créneau sur Planity (lien en bio)
#sainteannebarber #montpellier #barbershop #barbermontpellier

**05** — S'installer, fermer les yeux, laisser faire. La barbe retrouve sa ligne 💈
📍 10 rue Ranchin, Montpellier · 📅 Réservez votre moment sur Planity (lien en bio)
#sainteannebarber #montpellier #barbershop #barbiermontpellier

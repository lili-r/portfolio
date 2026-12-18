# Carte de vœux 2027 — « 2027 en nuances »

Site statique, un seul fichier (`index.html`) + images et vidéo. Destination : **voeux.julieramier.com** (Vercel, Root Directory = `voeux`).
Lien personnalisé : `https://voeux.julieramier.com/?pour=Prénom`. Page en `noindex` (pas de référencement).

## Parcours
1. **Ouverture** : pivoine en bouton qui s'ouvre et se referme en boucle (vidéo), « Faites le point, choisissez votre cap. — Touchez son cœur ».
2. **Vœux** : composition typo posée dans la fleur (lettrine Ballet blanche, « MEILLEUR » et « 2027 » en Bodoni Moda, mode lumineux). La fleur reste fixe, le texte défile.
3. **Réglages** : la même fleur, modifiée en direct.
   - Couleur : Carmin, Corail, Vieux rose, Prune + couleur sur mesure (la couleur ne change que la fleur).
   - Calme ↔ Intensité : pâle et désaturée ↔ électrique.
   - Prudence ↔ Audace : lignes de construction qui se dessinent puis tournent.
   - Solo ↔ Équipe : 0 à 6 pastilles-pictos en verre, sur une ligne.
   - Continuité ↔ Renouveau : fil doré continu autour de la fleur ; la fleur se referme et refleurit.
   - Ombre ↔ Lumière : fondu vers la fleur de lumière (canvas, calée au pixel sur la vidéo).
   - Trois mots clés (capitales espacées sur la fleur), images rondes autour de la fleur.
4. **Fin** : fond d'écran (smartphone 1170×2532 ou ordinateur 2560×1440, image seule + mots), partage du lien, P.-S. signé JULIE RAMIER (R en lettrine).

## Fichiers
- `pivoine-boucle-hd.mp4` : boucle aller-retour de l'éclosion (1080p, image-clé toutes les secondes pour les sauts).
- `pivoine-16-9.jpg` / `pivoine-bouton-16-9.jpg` : fleur ouverte / bouton (ouverture, export ordinateur).
- `pivoine-ouverte-video.jpg` / `pivoine-lumiere-video.jpg` : image de la vidéo fleur ouverte + fleur de lumière recalée dessus.
- `pivoine-lumiere-16-9.jpg`, `pivoine-macro-9-16.jpg`, `pivoine-macro-lumiere-9-16.jpg` : exports.
- `og.jpg` : aperçu de partage.
- `sources/` : rendus Weave originaux en pleine qualité (non mis en ligne, voir `.vercelignore`).

## À surveiller
- iPhone : le fondu lumière a posé problème dans l'app Claude ; à revérifier dans Safari sur le vrai site.

## Mise en ligne (Vercel)
- Projet Vercel relié au dépôt `portfolio`, **Root Directory = `voeux`**.
- La carte vit sur la branche **`voeux-2027`** (pas sur `main`) : le domaine `voeux.julieramier.com` est relié à cette branche dans Settings → Domains → Git Branch.
- Chaque poussée sur `voeux-2027` met le site à jour automatiquement.

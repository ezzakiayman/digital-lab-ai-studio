# GitHub et autre compte · 27 novembre 2026

L’utilisateur autorise explicitement la publication du projet et de ses compétences sur son GitHub pour les réutiliser avec un autre compte. Les dépôts retenus sont privés : ezzakiayman/digital-lab-ai-studio pour le projet et ezzakiayman/codex-skills pour les dossiers digital-lab-project et presentation-video. Le dépôt existant digital-lab-flux est une autre application et doit rester inchangé.

Le projet source inclut les composants, les timelines JSON, les scripts de préparation, synthèse, alignement, contrôle et livraison Google, les documents, les deux compétences, les éléments de charte approuvés et une démonstration technique silencieuse de douze secondes. Le démarrage et le rendu génériques utilisent cette démonstration ; la propriété historique reste sélectionnable. Les leçons de production nécessitent leurs médias locaux. Aucun MP4 livré n’est modifié par cette préparation.

Les médias de production et les originaux de référence restent locaux. Aucune clé, autorisation OAuth, donnée de suivi privée, archive DPAPI, document d’inspecteur ou poids de modèle ne doit être publié. Le constructeur scripts/build-github-snapshot.py utilise une sélection explicite et un contrôle de motifs de secrets ; il retire les champs pronunciationDictionaryLocators de sept plans historiques dans la copie exportée seulement, sans altérer les originaux. Le nouveau compte doit recréer ses propres dictionnaires si nécessaire.

Pour reprendre, cloner le dépôt privé avec un compte GitHub autorisé, ouvrir sa racine dans Codex et lire docs/github-reuse.md. scripts/setup-project.ps1 installe les dépendances verrouillées, vérifie le démarrage portable et peut installer les compétences sans écraser une copie différente. Les clés et OAuth sont configurés par le destinataire. La surveillance planifiée est à recréer dans son compte ; le script ne transfère pas l’automatisation ni l’historique de notifications.

Le dépôt codex-skills doit être mis à jour en conservant ses autres projets et agents. Les règles restent inchangées : contenu source et narration intouchables hors accord précis, charte, mathématiques professionnelles, prononciation native avec la voix principale et accent français, contrôle encodé et révision du même fichier Drive.

Publication vérifiée : https://github.com/ezzakiayman/digital-lab-ai-studio (privé, branche par défaut codex/portable-studio, premier commit 002cc7f) et https://github.com/ezzakiayman/codex-skills (privé, main, premier ajout Digital Lab 0cda54e). Les autres dossiers de compétences sont conservés. Le clone de publication contient une installation neuve issue du verrou : TypeScript, vingt tests studio, douze tests Google simulés, quatre tests de surveillance, build Next et contrôles DOM desktop/mobile passent. Le rendu autonome produit 360 images, environ 12,011 s, H.264/AAC 1920×1080 à 30 images/s ; décodage complet et images relues, sans appel de synthèse. Les anciennes leçons signalent des médias absents, attendus dans cette distribution de sources : leurs voix ne sont pas certifiées par ce contrôle.

Le test initial de démonstration a détecté un champ timingMethod manquant ; corrigé et couvert par un test de la timeline par défaut. Un débordement du sélecteur sur mobile a été corrigé dans le studio, sans changement des rendus de leçons. Le verrou reste inchangé. npm signale une vulnérabilité modérée et le build une alerte Next.js ; le build a passé après la relance prévue par son rappel. La mise à jour de sécurité reste à examiner avant une exposition publique ; aucune mise à jour forcée ni déploiement.

L’état des contrôles GitHub Actions doit être lu séparément : les résultats locaux ne signifient pas qu’une exécution distante est terminée. Le reçu local de publication est outputs/github-publication/publication.json. Les compétences Digital Lab sont synchronisées dans la copie du projet, l’installation, le miroir local et le dépôt GitHub ; les différences préexistantes de la compétence présentation installée sont conservées.


## Accès public demandé · 27 novembre 2026

À la demande explicite de l’utilisateur, le dépôt Digital Lab devient public : https://github.com/ezzakiayman/digital-lab-ai-studio. Il contient déjà les deux compétences dans skill/ et peut être partagé sans invitation. Le dépôt général codex-skills reste privé pour préserver les autres projets. Cette décision remplace uniquement les indications antérieures de visibilité privée du dépôt Digital Lab.

Les deux commits de l’historique alors publié ont été contrôlés : 586 blobs distincts, aucun motif de clé détecté, aucun document ou média de production interdit, aucun locateur de dictionnaire privé dans les plans. Après changement de visibilité via GitHub, lecture anonyme de l’API et de la page du dépôt réussie en HTTP 200. Les autorisations, médias locaux, données privées et l’automatisation du compte d’origine restent exclus. Aucun rendu ou lien Drive n’est modifié.

## Reproduire un rendu sur un autre poste

Pour poursuivre le projet, cloner digital-lab-ai-studio, ouvrir sa racine dans Codex et suivre `docs/github-reuse.md`. Charger les deux compétences fournies dans `skill/`, avec leurs dossiers de références. Si une installation locale existe déjà, comparer sa version à la copie du projet. Le script d’installation signale les différences. Pour isoler un écart, relever le commit du projet avec `git rev-parse HEAD` et comparer l’empreinte de `SKILL.md` et de la référence de la leçon sur les deux postes.

Pour retrouver une leçon précise, identifier sa version validée et son entrée de rendu dans la référence de la leçon. Vérifier le PPTX approuvé, le plan ou la timeline, les visuels, les prises audio et leurs repères, ainsi que les polices Arial et Cambria Math lorsqu’elles sont requises. Utiliser les mêmes sources autorisées et les prises validées pour une reproduction de la même version. Utiliser `npm ci` avec le verrou du commit choisi et comparer les versions effectives de Node.js, Chromium et FFmpeg si un écart persiste. Comparer durée, audio et images aux mêmes repères avec l’export validé. Une nouvelle synthèse vocale et un changement de police peuvent modifier le résultat.

`node scripts/doctor.mjs --portable` et `npm run render:demo` vérifient le studio et sa démonstration silencieuse. Pour une leçon de production, signaler les entrées manquantes avant le rendu. Transférer les médias autorisés séparément par un canal privé, et configurer les accès du poste destinataire avec ses propres identifiants. La procédure conserve la révision demandée et ses règles de contenu.

## Passation à un collaborateur avec une leçon témoin

Pour transmettre la méthode, fournir en privé le studio versionné avec ses deux compétences, une timeline de production, les prises vocales qu’elle référence et le MP4 livré de la même révision. Placer le MP4 témoin dans un dossier distinct de la sortie de rendu. Une première reproduction avec les prises existantes permet de vérifier la charte, la voix et la synchronisation avant de passer à un nouveau PPTX. Le kit collaborateur du 27 novembre utilise 1AC semaine 3 VDP1 V5, sept WAV, 3 682 images à 30 i/s, et quatre images de contrôle aux indices 446, 2628, 3007 et 3125. Les personnes autorisées échangent les médias par un canal privé. Pour une nouvelle leçon, fournir son storyboard et le profil vocal validé pour cette leçon.

## Reprise dans Codex Cloud

Pour reprendre sur Codex Cloud, ouvrir un nouveau chat dans un environnement Cloud et utiliser le prompt de docs/codex-cloud.md. Le prompt reprend la branche publiée, le handoff et les deux compétences. Vérifier le checkout et la démonstration avant de produire. Les médias privés et les accès Google nécessitent leur propre configuration. Le statut de la surveillance locale doit être vérifié avant d’en configurer une autre.

Le 30 novembre 2026, le commit 7d225cb a passé npm ci, les 21 tests, TypeScript et doctor --portable sous Debian 13 avec Node 24.22.3. Si le téléchargement direct du navigateur Remotion échoue dans Codex Cloud, relancer avec le proxy hérité et des dossiers XDG inscriptibles. Commande vérifiée dans cette session :

```sh
NODE_USE_ENV_PROXY=1 XDG_CACHE_HOME=/tmp/digital-lab-cache XDG_CONFIG_HOME=/tmp/digital-lab-config npm run render:demo
```

Le MP4 de démonstration a été décodé intégralement et sa piste AAC est silencieuse. Voir PROJECT_HANDOFF.md pour les mesures et les éléments nécessaires à une reprise de production.

# Reprendre Digital Lab dans Codex Cloud

Ouvrir un nouveau chat avec **Travailler dans → Cloud → Default environment**. Copier le prompt ci-dessous. L’environnement par défaut peut démarrer sans dépôt préconfiguré.

## Prompt de reprise

Reprends Digital Lab AI Studio dans cet environnement Codex Cloud. Utilise le dépôt public https://github.com/ezzakiayman/digital-lab-ai-studio, branche codex/portable-studio. Utilise le checkout correspondant s’il existe. Sinon, clone cette branche. Vérifie le commit avec git rev-parse HEAD.

Lis AGENTS.md, PROJECT_HANDOFF.md, docs/production-runbook.md et les deux compétences dans skill/. Le workflow couvre les vidéos de maths VM et VDP de collège. Conserve mot pour mot le contenu pédagogique et la voix off du storyboard. Toute correction de contenu demande mon accord précis. Réutilise la charte Digital Lab et le profil vocal approuvé pour chaque leçon. Chaque livraison comprend le MP4 vérifié et le ZIP privé du projet After Effects modifiable de la même version. Dans Drive, une révision met à jour le fichier MP4 existant et conserve son lien.

Commence par vérifier l’environnement et le dépôt avec npm ci, npm test, npm run typecheck et node scripts/doctor.mjs --portable. Si les outils de rendu sont disponibles, lance npm run render:demo et vérifie le MP4 de démonstration silencieuse. Indique le commit, les contrôles réussis et les éléments nécessaires pour reprendre une leçon de production. Attends ma prochaine consigne avant de produire ou de publier une vidéo, de modifier Drive ou Sheets ou de recréer la surveillance.

## Médias et accès de production

Le dépôt fournit le code, les timelines, les guides et les compétences. Les PPTX privés, la narration, les livrables et les polices de production sont à apporter par un canal privé autorisé. Pour une nouvelle voix, configurer le fournisseur et les secrets dans l’environnement Cloud si nécessaire. Les accès Google du poste Windows et la surveillance locale toutes les deux heures demandent une configuration séparée. Vérifier le rendu des polices et la fidélité d’une leçon témoin avant de livrer depuis un nouvel environnement. L’ouverture du projet .aep se vérifie dans After Effects sur le poste de montage.

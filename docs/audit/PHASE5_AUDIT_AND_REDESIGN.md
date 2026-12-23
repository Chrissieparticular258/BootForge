# BootForge — Phase 5 : Nouvel Audit Complet & Refonte Desktop (Linux GTK4 & Windows PyQt6)

**Date :** 2026-12-23  
**Base :** `main` @ `39fe968`  
**Périmètre audité :** `engine/`, `bootforge_ui/` (GTK4/Libadwaita), `bootforge_win/` (PyQt6), `packaging/`, `assets/screenshots/`

---

## 1. Synthèse de l'audit visuel & code

L'inspection complète des 5 captures natives (`assets/screenshots/*.png`), l'analyse statique (`ruff`, `mypy`) et la lecture ligne par ligne des modules moteur et UI ont révélé les défauts majeurs suivants :

### A. Défauts d'ergonomie & de fluidité desktop (observés sur captures & code)
1. **Boutons d'action principale et carte de partitions coupés hors écran (`views_direct.py`, `views_ventoy.py`)** : sur Linux GTK4, la `PartitionMapWidget` et la barre d'action (*Créer la clé*, *Exécuter Ventoy*) se trouvaient dans le `Gtk.ScrolledWindow`, obligeant à faire défiler pour voir ou cliquer le CTA principal.
2. **Mode Simple déséquilibré & étape 3 absente (`bootforge-simple.png`)** : grande zone vide en bas de fenêtre sans carte de synthèse pré-vol (`ISO → Clé USB`).
3. **Barre d'état redondante (`PRÊT  Prêt`)** : badge texte + message identiques côte à côte.
4. **Incohérence chromatique** : mélange de boutons bleus (`suggested-action`), de commutateurs/radios roses/magenta (thème hôte GTK ou `#D92654` côté Windows) et de bordures orange.
5. **Catalogue ISO perfectible (`bootforge-catalog.png`)** :
   - Versions dupliquées dans les titres (`Ubuntu Desktop 24.04.2 LTS · 24.04.2 LTS`).
   - Icône d'engrenage générique identique pour toutes les distributions.
   - Absence de barre de recherche et de détection des ISOs déjà téléchargées sur disque.
6. **Absence de garde-fous desktop essentiels** :
   - Pas de confirmation de fermeture lorsqu'une écriture USB est en cours (risque de corruption de clé).
   - Pas de raccourcis clavier (`Ctrl+R`, `Ctrl+L`, `Ctrl+O`, `Ctrl+Shift+M`, `Ctrl+U`, `Ctrl+1..4`).
   - Pas de rafraîchissement automatique à chaud (`hotplug`) lors du branchement/débranchement d'une clé USB sous Linux.
   - Journal de logs non borné (ralentissement UI lors de longues passes `badblocks` ou copies multi-Go).
   - Badge de mise à jour disponible éphémère (toast 4 s sans indicateur persistant dans l'en-tête).

### B. Bugs fonctionnels, sécurité & intégrité corrigés
| Module | Bug détecté | Correction appliquée |
| :--- | :--- | :--- |
| `engine/net_security.py` | Téléchargements interrompus avec `Content-Length` connu potentiellement acceptés si `expected_sha256` absent ; débit final affiché à `0.0` ; `User-Agent` figé à `1.1`. | Vérification stricte `received != total` (`OSError` + suppression `.part`), calcul du débit moyen réel et `_user_agent()` dynamique depuis `engine.__version__`. |
| `engine/bootforge_engine.py` | Branche `split_wim` utilisant `shutil.copy2` (bloquant sans débit Mo/s et sujet à `EPERM` sur FAT32) ; copie Ventoy sans contrôle préalable d'espace libre ; sauvegarde `.img` non atomique laissant des fichiers corrompus ; `badblocks` non interrompu proprement sur `SIGTERM` ; noms `unattend_profiles`/`create_persistence` insuffisamment filtrés ; benchmark non throttlé sans `speed_bps` ; fuite potentielle de `_EVENT_LOG_FP` ; erreur mypy sur `stream_ctx`. | Réutilisation de `copy_tree_with_progress(..., exclude_path=install_wim)` (flux chunké, skip symlinks, `speed_bps`), pré-vérification `shutil.disk_usage(vroot).free`, écriture `.part` + `fsync` + `os.replace`, handler `SIGTERM` relayé vers `_ACTIVE_SUBPROC`, nettoyage `SAFE_SCRIPT_NAME_RE`, throttling benchmark + `speed_bps`, fermeture de l'ancien fd log et typage `stream_ctx: Any`. |
| `engine/win_backend.py` | Mêmes problèmes dans `split_wim` (`shutil.copy2`), copie Ventoy sans contrôle `free_bytes`, sauvegarde `.img` non atomique, benchmark sans `speed_bps` et nom XML non filtré. | Alignement complet avec les corrections Linux. |
| `engine/iso_inspector.py` | `x64/sources/install.esd` non listé ; `compute_hashes()` impossible à annuler en cours de lecture d'une grosse ISO. | Ajout du candidat `x64/sources/install.esd` et du paramètre optionnel `cancel_check` levant `InterruptedError`. |
| `engine/catalog.py` | Versions dupliquées dans `name` ; `default_downloads_dir()` ignorant `XDG_DOWNLOAD_DIR` ; pas de détection locale des fichiers déjà téléchargés ; pas d'unités localisées `GB`/`MB`. | Noms nettoyés, métadonnées `icon_key`/`accent`, prise en charge `user-dirs.dirs`, helpers `catalog_item_filename()` & `find_downloaded_catalog_path()`. |
| `engine/i18n.py` & `bootforge_win/theme.py` | Divergence de casse sur Linux (`bootforge/settings.json` vs `BootForge/settings.json`) et écriture non atomique de `set_current_language()`. | Chemin unifié `bootforge/settings.json`, écriture atomique `.tmp` + `os.replace()`, ajout des clés FR/EN manquantes (badges d'état, garde fermeture, synthèse étape 3, recherche catalogue, Ventoy). |
| `engine/disk_utils.py` | 2 erreurs mypy sur `ID_VENDOR_ID` / `ID_MODEL_ID` (`str | None`) et variable `gib` inutilisée. | Typage sûr et nettoyage. |
| `bootforge_ui/views_toolbox.py` | `self._btn_qemu.set_label(...)` écrasait et détruisait l'icône `Adw.ButtonContent` lors du changement de langue. | Remplacé par `set_button_text(self._btn_qemu, ...)`. |
| `bootforge_ui/window.py` | Nombreux libellés codés en dur en français ; `Adw.AboutDialog` avec icône générique ; pas de hotplug ni de garde de fermeture ; journal illimité. | Traduction intégrale FR/EN, icône `bootforge`, `Gio.VolumeMonitor` debouncé (650 ms), `Adw.AlertDialog` sur `close-request`, raccourcis `Ctrl+*`, buffer limité à 1 500 lignes, pastille de MàJ persistante. |
| `bootforge_ui/views_ventoy.py` | Locale XML `fr-FR` figée même en mode anglais ; libellés CTA codés en dur dans `sync_sensitivity()` ; pas de glisser-déposer multi-ISO. | Locale dynamique (`fr-FR`/`en-US`), traduction `t()`, glisser-déposer `Gdk.FileList` directement sur la file Ventoy. |
| `bootforge_win/window.py` | **Bug critique :** `PreflightDialog(deps=None, on_refresh=self.refresh_devices)` affichait toujours des outils vides et rafraîchissait les disques au lieu des dépendances. De plus `show_toast()` créait des `QTimer.singleShot` concurrents fermant prématurément le toast suivant. | Appel réel à `check_system_dependencies()`, `QTimer` unique réutilisable + couleurs sémantiques (`success`/`warn`/`error`/`info`), garde `closeEvent`, raccourcis clavier, `setMaximumBlockCount(1500)`, pastille MàJ persistante. |
| `bootforge_win/theme.py` | Propriété QSS invalide `opacity: 0.45` sur `QPushButton:disabled`. | Remplacée par de vraies couleurs de fond/bordure/texte désactivées + thème **Cobalt Électrique** unifié avec GTK4. |
| `bootforge_win/views_catalog.py` | Erreur mypy `None in str` dans `_on_download_done` et titre inséré en HTML sans échappement. | Correspondance sûre via `catalog_item_filename()`, `html.escape()`, barre de recherche, badges monogrammes OS et détection locale. |
| `bootforge_win/views_ventoy.py` | Erreur mypy `var-annotated` sur `auto_install`. | Typage explicite ajouté. |

---

## 2. Système de design unifié (« Precision Studio »)

Appliqué de façon cohérente sur **Linux GTK4/Libadwaita** et **Windows PyQt6** :
- **Palette unifiée** : Cobalt électrique (`#2563EB` / `#3B82F6`) comme accent principal, Émeraude (`#10B981`) pour prêt/succès, Cyan (`#06B6D4`) pour info/Linux, Ambre (`#F59E0B`) pour avertissement/Windows, Cramoisi (`#EF4444`) pour actions destructrices, Violet (`#8B5CF6`) pour la persistance `ext4`.
- **Barre d'action ancrée en bas** dans *Flash direct* et *Multi-Boot Ventoy* : la carte de partitions et le bouton principal restent **toujours visibles sans défilement**.
- **Mode Simple en vraies 3 étapes** avec grande zone de glisser-déposer et **carte de synthèse en direct** (`ISO → Clé USB`) passant au vert émeraude quand tout est prêt.
- **Barre d'état épurée** : pastille lumineuse unique + message contextuel + débit temps réel + barre de progression fine + pourcentage + bouton *Annuler* contextuel + compteur *Journal*.
- **Catalogue enrichi** : badges monogrammes colorés par OS (`Ub`, `Lm`, `Db`, `Sr`, `Gp`, `Kl`), recherche instantanée, détection automatique des fichiers déjà présents dans *Téléchargements* et bouton d'ouverture du dossier.

---

## 3. Résultats de vérification exécutés

| Vérification | Résultat |
| :--- | :--- |
| Suite complète `unittest` (`/usr/bin/python3 -m unittest discover -s engine/tests -v`) | **`Ran 56 tests in 1.328s — OK` (0 skipped, 0 failure)** *(inclut un test AST garantissant 0 clé `i18n` manquante)* |
| Analyse `ruff` critique (`F821,F601,PLE,E9,B905`) | **`All checks passed!` (0 erreur)** *(5 doublons `F601` préexistants dans `engine/i18n.py` supprimés)* |
| Audit zéro emoji (`bootforge_ui/`, `bootforge_win/`, `engine/`) | **`TOTAL_EMOJIS_REMAINING=0`** *(icônes vectorielles `QPainter` 2× DPR dans `bootforge_win/icons.py`, coche `assets/check_white.png`, icônes symboliques Adwaita SVG sous Linux + `librsvg2-common` ajouté aux dépendances `.deb`)* |
| Packaging Linux (`bash packaging/build_deb.sh`) | **`bootforge_1.0.1_all.deb` (1,5 Mo) & `BootForge-1.0.1-linux.tar.gz` (1,5 Mo) régénérés** |
| Captures live GTK4 & PyQt6 sous `xvfb-run` | **8 captures générées et vérifiées visuellement** *(modes Simple, Avancé, Multi-Boot Ventoy et Catalogue ISO sur Linux GTK4 et Windows PyQt6)* |

---

## 4. Points restant à valider hors de cette VM headless

1. **Test réel Windows 10/11 & flash USB physique** : les captures Windows PyQt6 ont été rendues sur Linux via `xvfb-run` (`QT_QPA_PLATFORM=xcb`) avec un périphérique USB simulé ; l'élévation UAC, `diskpart`, `Ventoy2Disk.exe` et l'amorçage matériel réel restent à valider sur un poste Windows avec une clé dédiée.
2. **Test réel Linux sur périphérique USB physique** : le packaging `.deb`, le rendu GTK4/Libadwaita et les tests unitaires ont tous réussi, mais le flashage réel sur clé physique reste à confirmer hors VM.

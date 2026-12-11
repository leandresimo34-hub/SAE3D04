# Journal technique — SAÉ 3D04 (ordre chronologique et logique)

## 1. Préparation matérielle, iDRAC et déploiement des serveurs (07/12/2026)

### 1.1 Accès et sécurisation de l'interface iDRAC
* Connexion initiale sur l'interface d'administration hors-bande Dell **iDRAC** avec les identifiants par défaut (`root` / `calvin`).
* Modification immédiate du mot de passe par défaut pour des raisons de sécurité et configuration réseau d'iDRAC sur les serveurs.
* **Captures associées :**
  * `images/1579488664621285567_0_image.png`
  * `images/1579488756153716766_0_image.png`
  * `images/1579489242353238067_0_IMG_7471.jpg` à `images/1579489242353238067_5_IMG_7479.jpg`

### 1.2 Diagnostic matériel et configuration du contrôleur RAID
* **Incident sur le serveur `.17` (07/12/2026 à 15h04–15h22) :** détection d'un problème de composant / redondance ou de détection de carte SD (investigation menée ; respect de la consigne imposant de ne pas installer d'OS sur carte SD).
  * **Captures associées :** `images/1579498944675848322_0_image.png`, `images/1579503455507320882_0_image.png`
* **Configuration du RAID Controller (07/12/2026 à 15h33–15h40) :**
  1. Démarrage du serveur et accès au BIOS / paramètres matériels via `F2` → *Device Settings* → *RAID Controller*.
  2. Ouverture de *Configuration Management*, nettoyage de l'ancienne configuration inutilisée (*Clear Configuration*), choix du niveau RAID adapté, puis validation via *Create Virtual Disk*.
  * **Captures associées :** `images/1579506139765276723_0_image.png`, `images/1579507340942770237_0_image.png`

### 1.3 Installation des systèmes d'exploitation et configuration réseau/DNS
* **Montage ISO via la console virtuelle (07/12/2026 à 16h38) :** ouverture de la console virtuelle iDRAC, sélection de *Média virtuel* → *CD/DVD* pour monter l'image ISO (*Map*), puis démarrage sur le *Boot Manager* pour lancer l'installation.
* **Configuration réseau et DNS sur Windows Server (07/12/2026 à 17h08–17h30) :**
  * Identification de l'interface réseau `10 Gb/s` (`Slot 1 Port 1`) via la commande PowerShell `Get-NetAdapter`, configuration de l'adressage IP et vérification avec `ipconfig` (`images/1579530013055910069_0_image.png`).
  * Correction d'une erreur d'adresse DNS (`images/1579535534857130157_0_IMG_7500.jpg`).
* **Déploiement initial de Proxmox VE (07/12/2026 à 17h21) :**
  * **Captures associées :** `images/1579533202304016456_0_IMG_7483.jpg` à `images/1579533202304016456_7_IMG_7499.jpg`
* **Installation du rôle Hyper-V sur Windows Server (07/12/2026 à 17h54) :**
  * Ajout du rôle Hyper-V via le Gestionnaire de serveur (conservation des fonctionnalités par défaut, migration laissée désactivée à ce stade, validation de la confirmation et installation).
  * **Captures associées :** `images/1579541661548019886_0_image.png` à `images/1579541661548019886_4_image.png`

---

## 2. Virtualisation imbriquée et déploiement des VMs (08/12/2026 – 09/12/2026)

### 2.1 Activation de la virtualisation imbriquée (Nested Virtualization)
* **Sur Hyper-V / Windows Server (08/12/2026 à 08h29–08h30) :** activation de l'exposition des extensions de virtualisation sur la VM ciblée (en adaptant `<VMName>`) et vérification que le paramètre renvoie bien `True` (`images/1579762131987861545_0_image.png`).
* **Sur Proxmox VE (08/12/2026 à 09h24) :** configuration du type de processeur des VMs sur `host` afin d'autoriser la virtualisation imbriquée (`images/1579775619691184138_0_image.png`).

### 2.2 Déploiement des hyperviseurs enfants et des VMs de test *(recalé chronologiquement)*
> *Note chronologique : ces captures ont été envoyées en décalé le 10/12/2026 (à 09h59 et 10h01), mais correspondent techniquement aux opérations réalisées le 09/12/2026 juste après la mise en place de l'hyperviseur parent.*
* **Création de deux hyperviseurs enfants** au sein de l'infrastructure imbriquée (`images/1580509320498512024_0_IMG_7510.jpg` à `images/1580509320498512024_3_IMG_7513.jpg`).
* **Création de 4 machines virtuelles invitées** (2 Windows et 2 Debian, soit 1 VM Windows et 1 VM Debian sur chaque hyperviseur enfant) (`images/1580509859332231248_0_IMG_7515.jpg`, `images/1580509859332231248_1_IMG_7516.jpg`).
* **Point d'attention sur les pilotes Windows sous Proxmox (08/12/2026 à 09h41–11h01) :** nécessité d'importer l'image ISO `virtio-win`, d'ajouter un second lecteur CD/DVD lors de l'installation et d'injecter les pilotes VirtIO pour la détection des disques et interfaces réseau Windows.

### 2.3 Résolution d'une saturation disque (`IO-error`) et agrandissement du stockage (09/12/2026)
* **Problème rencontré :** l'espace disque initial des hyperviseurs enfants (32 GiB avec allocation fine *thin provisioning* sur `local-lvm`) a été saturé par les disques des VMs invitées, provoquant des erreurs d'écriture (`IO-error`).
* **Résolution appliquée (09/12/2026 à 18h19) :**
  1. Agrandissement du disque virtuel de l'hyperviseur enfant depuis l'interface de l'hyperviseur parent.
  2. Extension de la partition `/dev/sda3` avec `cfdisk` et redimensionnement du volume logique, faisant passer `local-lvm` de **11,80 GiB** à **75,81 GiB** sur les deux hyperviseurs enfants.
  * **Capture associée :** `images/1580272595729911912_0_IMG_7527.jpg`

---

## 3. Réseau, VLANs, SDN et isolation des flux (08/12/2026 – 09/12/2026)

### 3.1 Pare-feu ICMPv4 et tests de connectivité de base
* **Règle pare-feu Windows (08/12/2026 à 17h06 et 09/12/2026 à 18h50) :** activation de la règle autorisant les requêtes ICMPv4 entrantes (`ping`) sur toutes les machines Windows afin de permettre les tests de connectivité et d'isolation réseau sans blocage par défaut :
  ```powershell
  New-NetFirewallRule -DisplayName "Autoriser Ping ICMPv4" -Direction Inbound -Protocol ICMPv4 -IcmpType 8 -Action Allow
  ```
* **Tests d'interconnexion (08/12/2026 à 17h45) :** étude de la mise en place d'un tunnel / passerelle entre deux VMs sur chaque hyperviseur pour simplifier le routage inter-hyperviseurs.

### 3.2 Activation de `VLAN aware`, configuration SDN (Zones / VNets) et validation *(recalé chronologiquement)*
> *Note chronologique : l'activation du mode `VLAN aware` (postée le 10/12 à 09h56) a été réalisée le 09/12/2026 en amont de la création de la Zone et des VNets.*
1. **Activation du mode `VLAN aware` :** passage des ponts réseau des hyperviseurs en mode *VLAN aware* et validation de la configuration (`images/1580508611090845726_0_IMG_7521.jpg` à `images/1580508611090845726_3_IMG_7524.jpg`).
2. **Création de la Zone et des VNets SDN (09/12/2026 à 18h19) :** configuration dans *Datacenter > SDN* d'une Zone VLAN, création des VNets dédiés et application globale via *Apply* (`images/1580272688944119950_0_IMG_7528.jpg`, `images/1580272688944119950_1_IMG_7529.jpg`).
3. **Rattachement des VMs et validation de l'isolation (09/12/2026 à 18h50) :**
   * Liaison des cartes réseau virtuelles des VMs aux VNets correspondants.
   * Validation par tests de `ping` montrant que la communication passe au sein d'un même VNet et que l'isolation entre VNets distincts est effective.
   * **Captures associées :** `images/1580280609115480114_0_IMG_7530.jpg` à `images/1580280609115480114_5_IMG_7541.jpg`

---

## 4. Mise en cluster, migration à chaud et Haute Disponibilité (09/12/2026 – 10/12/2026)

### 4.1 Migration à chaud (Live Migration) sous Hyper-V (09/12/2026 à 17h07–17h44)
* Configuration et exécution d'une migration à chaud d'une machine virtuelle Linux entre deux nœuds Hyper-V tout en maintenant un `ping` continu afin de vérifier la continuité de service.
* **Captures et démonstration vidéo :**
  * `images/1580254512936132700_0_image.png`
  * `images/1580254562248429628_0_image.png`
  * `images/1580254703856517273_0_image.png`
  * `images/1580256377677422692_0_image.png`
  * `images/1580256423097540841_0_image.png`
  * Démonstration vidéo : `https://youtu.be/pdj5pPhguMA`

### 4.2 Mise en cluster Proxmox à 2 nœuds (`pve` et `pve2`) et résolution d'erreurs (10/12/2026 à 09h39–09h45)
1. **Initialisation du cluster (09h39) :** création du cluster sur le 1ᵉʳ hyperviseur enfant (`10.202.175.10`) via *Datacenter > Cluster* et copie des informations de jonction (`images/1580504318593728613_0_IMG_7544.jpg`, `images/1580504318593728613_1_IMG_7545.jpg`).
2. **Incident 1 — `this host already contains virtual guests` (09h42) :**
   * *Cause :* le 2ᵉ nœud hébergeait déjà des VMs actives, ce qui interdit sa jonction à un cluster existant.
   * *Résolution :* sauvegarde des VMs au format `.zst` dans `local > Backups`, puis suppression des VMs sur le 2ᵉ nœud (`images/1580505065150619769_0_IMG_7546.jpg` à `images/1580505065150619769_3_IMG_7549.jpg`).
3. **Incident 2 — `can't add existing node 'pve'` (09h44) :**
   * *Cause :* les deux nœuds possédaient le même nom d'hôte par défaut (`pve`).
   * *Résolution :* renommage du 2ᵉ nœud en `pve2`, mise à jour du fichier `/etc/hosts` et redémarrage (`images/1580505456269332484_0_IMG_7553.jpg`) :
     ```bash
     hostnamectl set-hostname pve2
     # Mise à jour de /etc/hosts :
     # 10.202.175.11 pve.iutbeziers.fr pve2
     reboot
     ```
4. **Jonction au cluster et restauration des VMs (09h45) :** exécution de *Join Cluster* avec les informations actualisées et le mot de passe `root` de `10.202.175.10` (`TASK OK`), puis restauration des VMs depuis les archives `.zst` (`images/1580505832603259043_0_IMG_7550.jpg` à `images/1580505832603259043_2_IMG_7554.jpg`).

### 4.3 Ajout d'un 3ᵉ nœud Proxmox (`pve3`) pour le quorum et l'extension du cluster (10/12/2026 à 11h55)
* Déploiement complet d'un troisième hyperviseur Proxmox :
  1. Installation de Proxmox VE et renommage de l'hôte en `pve3` (noté `vpe3` dans la prise de notes rapide).
  2. Jonction au cluster existant.
  3. Activation du mode *VLAN aware*, application des VNets SDN et déploiement des VMs.
* **Captures associées :** `images/1580538566734254162_0_IMG_7558.jpg` à `images/1580538566734254162_7_IMG_7565.jpg`

### 4.4 Cluster de basculement et Haute Disponibilité (HA) sous Hyper-V (10/12/2026 à 09h49–10h52)
1. **Installation et validation du cluster (09h49) :** installation de la fonctionnalité *Clustering avec basculement* (*Failover Clustering*) dans le Gestionnaire de serveur, sélection des deux nœuds Hyper-V, exécution des tests de validation et création du cluster.
2. **Configuration des rôles de Haute Disponibilité (10h47–10h52) :**
   * Liaison des deux hyperviseurs et vérification croisée de la visibilité du cluster sur chaque nœud.
   * Ajout de rôles *Ordinateur virtuel* dans le Gestionnaire du cluster de basculement afin de placer les VMs critiques en Haute Disponibilité (`images/1580522476264493180_0_image.png`).
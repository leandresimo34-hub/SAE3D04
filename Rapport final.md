# Journal technique fusionné — SAÉ 3D04

---

## Jour 1 — 07/12/2026 : Socle matériel, stockage RAID et installation des deux hyperviseurs

### 1.1 Administration matérielle (iDRAC) et configuration RAID (serveurs Dell)

#### Manywordz402 & ayrox — 07/12/2026 à 14:24 — 14:26
Comment config un nouveau mot de passe sur idrac de dell :

![image.png](images/1579488664621285567_0_image.png)

on se connecte avec root et calvin

Pour des questions de sécurité on change le mot de passe

![image.png](images/1579488756153716766_0_image.png)

Configuration de iDRAC sur les serveurs :

![IMG_7471.jpg](images/1579489242353238067_0_IMG_7471.jpg)

![IMG_7472.jpg](images/1579489242353238067_1_IMG_7472.jpg)

![IMG_7476.jpg](images/1579489242353238067_2_IMG_7476.jpg)

![IMG_7477.jpg](images/1579489242353238067_3_IMG_7477.jpg)

![IMG_7478.jpg](images/1579489242353238067_4_IMG_7478.jpg)

![IMG_7479.jpg](images/1579489242353238067_5_IMG_7479.jpg)

> **Commentaire technique :** Prise en main de l'interface d'administration hors-bande iDRAC, connexion avec les identifiants constructeur (`root` / `calvin`), modification du mot de passe par défaut et paramétrage réseau des deux serveurs physiques.

---

#### Manywordz402 — 07/12/2026 à 15:04 — 15:40
Problème de composant sur le serveur en .17

![image.png](images/1579498944675848322_0_image.png)

![image.png](images/1579503455507320882_0_image.png)

problème de redondance ou de détection de carte SD, investigation en cours ...

POur avoir le RAID Controller on lance le serveur on va faire f2 et device settings puis raid controller

![image.png](images/1579506139765276723_0_image.png)

Dans configuration management, après avoir clear l'ancienne config (uniquement si elle n'est plus utilisé) on peut créer un nouveau disque . Bien choisir le RAID

![image.png](images/1579507340942770237_0_image.png)

eNSUITE dès que tout s'est rempli automatiquement on appui sur create virtual disk tout en haut

> **Commentaire technique :** Diagnostic d'une alerte matérielle sur la carte SD du serveur `.17`, passage par le BIOS (`F2` > *Device Settings* > *RAID Controller*), nettoyage de l'ancienne configuration RAID et création d'un disque virtuel sur les disques physiques.

---

#### Manywordz402 — 07/12/2026 à 16:38
Pour installer un OS avec la console virtuelle on clique en haut sur média virtuel, on choisi cd/dvd si c'est une iso puis on map, puis après on ouvrira le boot manager et on fait une install normale comme sur un pc

> **Commentaire technique :** Montage à distance des ISO d'installation via le *Média virtuel* iDRAC et démarrage via le *Boot Manager*.

---

### 1.2 Piste A — Windows Server et installation d'Hyper-V (serveur .17)

#### Manywordz402 — 07/12/2026 à 17:08 — 17:18
CONFIGURATION CARTE RESEAU WINDOWS SERVER

![image.png](images/1579530013055910069_0_image.png)

J'ai configurer dans windows pour voir quel est la bonne interface à 10 Gb/s avec la commande Get-NetAdapter

ensuite j'ai configurer la bonne qui était slot 1 port 1

Puis je vérifie avec ipconfig

> **Commentaire technique :** Identification de la carte réseau 10 Gb/s câblée (`Slot 1 Port 1`) sous Windows Server via PowerShell (`Get-NetAdapter`), configuration IP et vérification via `ipconfig`.

---

#### Manywordz402 — 07/12/2026 à 17:54
installation hyper v sur windows server (laisser cocher pour features, migration on laisse désactiver et défault stores on s'en fout. Puis on clique sur la case dans confirmation puis on peut installer

![image.png](images/1579541661548019886_0_image.png)

![image.png](images/1579541661548019886_1_image.png)

![image.png](images/1579541661548019886_2_image.png)

![image.png](images/1579541661548019886_3_image.png)

![image.png](images/1579541661548019886_4_image.png)

> **Commentaire technique :** Ajout et installation du rôle Hyper-V sur Windows Server.

---

### 1.3 Piste B — Installation et configuration initiale de Proxmox VE (serveur .18)

#### ayrox — 07/12/2026 à 17:21 — 17:30
Configuration de Proxmox via la carte SD

![IMG_7483.jpg](images/1579533202304016456_0_IMG_7483.jpg)

![IMG_7491.jpg](images/1579533202304016456_1_IMG_7491.jpg)

![IMG_7492.jpg](images/1579533202304016456_2_IMG_7492.jpg)

![IMG_7493.jpg](images/1579533202304016456_3_IMG_7493.jpg)

![IMG_7495.jpg](images/1579533202304016456_4_IMG_7495.jpg)

![IMG_7496.jpg](images/1579533202304016456_5_IMG_7496.jpg)

![IMG_7497.jpg](images/1579533202304016456_6_IMG_7497.jpg)

![IMG_7499.jpg](images/1579533202304016456_7_IMG_7499.jpg)

![IMG_7500.jpg](images/1579535534857130157_0_IMG_7500.jpg)

On a modifier l’adresse du DNS car on s’était trompé

> **Commentaire technique :** Déploiement de Proxmox VE sur le second serveur Dell, paramétrage réseau initial et correction de l'adresse du serveur DNS.

---

## Jour 2 — 08/12/2026 : Virtualisation imbriquée, pilotes et tests réseau initiaux

### 2.1 Piste A — Hyper-V : VMs et activation de la virtualisation imbriquée

#### Manywordz402 — 08/12/2026 à 08:29 — 08:30
Activer virtualisation imbriquée sur windows server :

ça doit renvoyer true et modifier vmname en fonction du nom de la vm

![image.png](images/1579762131987861545_0_image.png)

> **Commentaire technique :** Activation de la virtualisation imbriquée en PowerShell sur les VMs Hyper-V et contrôle du retour `True` afin d'héberger des hyperviseurs enfants.

---

### 2.2 Piste B — Proxmox VE : virtualisation imbriquée et contraintes pilotes Windows

#### Manywordz402 — 08/12/2026 à 09:24
faut mettre host dans proxmox pour virtualisation imbriquée

![image.png](images/1579775619691184138_0_image.png)

> **Commentaire technique :** Passage du type de processeur des VMs sur `host` dans Proxmox VE pour exposer les extensions matérielles de virtualisation aux hyperviseurs enfants.

---

#### Manywordz402 — 08/12/2026 à 09:41 — 11:01
pour les vm windows sur proxmox il faut un pilote qui s'appel virtio-win, pour l'ajouter il faut l'importer comme les autres iso et puis on rajoute un lecteur cd/dvd lors de l'installe et on injecte des pilotes avc le menu de gauche de proxmox

on voit que sur proxmox c'est pas fait pour windows car on a pleins de problèmes avec les pilotes faut mettre une iso

c chiant de con

> **Commentaire technique :** Montage de l'ISO `virtio-win` et chargement manuel des pilotes stockage/réseau VirtIO lors de l'installation de Windows sous Proxmox VE.

---

### 2.3 Réseau et connectivité inter-hyperviseurs (tests initiaux)

#### Manywordz402 — 08/12/2026 à 17:06 — 17:45
Rajouter la règle parefeu par défault sur toutes les machines windows pour éviter que ça bloque les ping pour les test

mise en place d'un tunnel fait avec deux vm

passerelle sur chaque hyperviseur

méthode plus simple d'après gemini

> **Commentaire technique :** Autorisation du ping (ICMPv4) sur les machines Windows et premier test de passerelle réseau entre les environnements avant de basculer vers deux architectures en clusters homogènes distincts.

---

## Jour 3 — 09/12/2026 : Déploiement des clusters imbriqués, migration à chaud Hyper-V et SDN Proxmox

### 3.1 Piste A — Hyper-V : Validation de la migration à chaud (*Live Migration*)

#### Manywordz402 — 09/12/2026 à 17:07 — 17:44
migration à chaud

Hyper 1  :

![image.png](images/1580254512936132700_0_image.png)

![image.png](images/1580254562248429628_0_image.png)

![image.png](images/1580254703856517273_0_image.png)

![image.png](images/1580256377677422692_0_image.png)

![image.png](images/1580256423097540841_0_image.png)

https://youtu.be/pdj5pPhguMA

Migration à chaud d'un vm linux en ping d'un noeud hyper v à un autre

> **Commentaire technique :** Mise en œuvre et validation vidéo de la migration à chaud (*Live Migration*) d'une VM Linux entre deux nœuds Hyper-V sans interruption du `ping`.

---

### 3.2 Piste B — Proxmox VE : Architecture imbriquée, stockage et segmentation SDN

#### ayrox — 09/12/2026 *(recalé chronologiquement depuis l'envoi décalé du 10/12 à 09:59 — étape 1 : nœuds enfants)*
Création de deux hyperviseur enfant (décalage temporel à placer après la création de l’hyperviseur parent, le 9/12/26)

![IMG_7510.jpg](images/1580509320498512024_0_IMG_7510.jpg)

![IMG_7511.jpg](images/1580509320498512024_1_IMG_7511.jpg)

![IMG_7512.jpg](images/1580509320498512024_2_IMG_7512.jpg)

![IMG_7513.jpg](images/1580509320498512024_3_IMG_7513.jpg)

> **Commentaire technique :** Création de deux VMs hyperviseurs enfants Proxmox sur l'hyperviseur parent.

---

#### ayrox — 09/12/2026 *(recalé chronologiquement depuis l'envoi décalé du 10/12 à 10:01 — étape 2 : VMs invitées)*
Création de 4 VM -> deux Windows et deux debian-> 1 de chaque sur chaque hyperviseur enfant.
(Décalage temporel à placer après la création des hyperviseurs enfant, le 9/12/26)

![IMG_7515.jpg](images/1580509859332231248_0_IMG_7515.jpg)

![IMG_7516.jpg](images/1580509859332231248_1_IMG_7516.jpg)

> **Commentaire technique :** Déploiement de 4 VMs de test (1 Windows et 1 Debian sur chacun des deux hyperviseurs enfants).

---

#### ayrox — 09/12/2026 à 18:19 *(étape 3 : extension du stockage des hyperviseurs enfants)*
Amélioration du stockage pour résoudre le problème sur les deux hyperviseur

![IMG_7527.jpg](images/1580272595729911912_0_IMG_7527.jpg)

> **Commentaire technique :** Extension de la capacité disque (`local-lvm`) sur les deux hyperviseurs enfants Proxmox pour éviter la saturation d'espace.

---

#### ayrox — 09/12/2026 *(recalé chronologiquement depuis l'envoi décalé du 10/12 à 09:56 — étape 4 : prérequis VLAN aware)*
Mise en place de Vlan aware sur les hyperviseurs et validation de son application. (envoyer en décalé, à placer avant la configuration de la zone et des VNets, le 9/12/26)

![IMG_7521.jpg](images/1580508611090845726_0_IMG_7521.jpg)

![IMG_7522.jpg](images/1580508611090845726_1_IMG_7522.jpg)

![IMG_7523.jpg](images/1580508611090845726_2_IMG_7523.jpg)

![IMG_7524.jpg](images/1580508611090845726_3_IMG_7524.jpg)

> **Commentaire technique :** Activation du mode *VLAN aware* sur les ponts réseau des hyperviseurs afin d'autoriser le transport des tags VLAN (802.1Q).

---

#### ayrox — 09/12/2026 à 18:19 — 18:50 *(étape 5 : création Zone/VNets SDN et tests d'isolation)*
Création de la zone puis création des vnet puis apply

![IMG_7528.jpg](images/1580272688944119950_0_IMG_7528.jpg)

![IMG_7529.jpg](images/1580272688944119950_1_IMG_7529.jpg)

Liaison entre les carte réseau des vm et les vnet pour appliquer l’isolation.
Activation de la règle permettant l’entrée des paquet ICMPv4 sur les machines Windows.
Test validé via les screen de pings qui prouve que l’isolation entre les VNet fonctionne.

![IMG_7530.jpg](images/1580280609115480114_0_IMG_7530.jpg)

![IMG_7531.jpg](images/1580280609115480114_1_IMG_7531.jpg)

![IMG_7537.jpg](images/1580280609115480114_2_IMG_7537.jpg)

![IMG_7538.jpg](images/1580280609115480114_3_IMG_7538.jpg)

![IMG_7540.jpg](images/1580280609115480114_4_IMG_7540.jpg)

![IMG_7541.jpg](images/1580280609115480114_5_IMG_7541.jpg)

> **Commentaire technique :** Création de la Zone VLAN et des VNets dans `Datacenter > SDN`, application (`Apply`), rattachement des cartes réseau des VMs aux VNets et validation par tests `ping` de l'isolation inter-réseaux.

---

## Jour 4 — 10/12/2026 : Finalisation des clusters et Haute Disponibilité (Proxmox VE & Hyper-V)

### 4.1 Piste B — Proxmox VE : Création du cluster (3 nœuds) et résolution d'incidents

#### ayrox — 10/12/2026 à 09:39 — 09:45
Création du cluster sur le 1ᵉʳ hyperviseur enfant (10.202.175.10) : initialisation du cluster dans Datacenter > Cluster et copie des informations de jonction.

![IMG_7544.jpg](images/1580504318593728613_0_IMG_7544.jpg)

![IMG_7545.jpg](images/1580504318593728613_1_IMG_7545.jpg)

Erreur this host already contains virtual guests : le 2ᵉ nœud hébergeait déjà des VMs (allumées). Correction : sauvegarde des VMs en .zst dans local > Backups, puis suppression des VMs sur le 2ᵉ nœud.

![IMG_7546.jpg](images/1580505065150619769_0_IMG_7546.jpg)

![IMG_7547.jpg](images/1580505065150619769_1_IMG_7547.jpg)

![IMG_7552.jpg](images/1580505065150619769_2_IMG_7552.jpg)

![IMG_7549.jpg](images/1580505065150619769_3_IMG_7549.jpg)

Erreur can't add existing node 'pve' : les deux nœuds avaient le même nom d'hôte pve. Correction : renommage du 2ᵉ nœud en pve2 (hostnamectl set-hostname pve2), mise à jour de /etc/hosts (10.202.175.11 pve.iutbeziers.fr pve2) et redémarrage (reboot).

![IMG_7553.jpg](images/1580505456269332484_0_IMG_7553.jpg)

Validation de la jonction et restauration : relance de Join Cluster avec les infos à jour et le mot de passe root de 10.202.175.10 (TASK OK), puis restauration des VMs depuis les sauvegardes .zst.

![IMG_7550.jpg](images/1580505832603259043_0_IMG_7550.jpg)

![IMG_7555.jpg](images/1580505832603259043_1_IMG_7555.jpg)

![IMG_7554.jpg](images/1580505832603259043_2_IMG_7554.jpg)

> **Commentaire technique :** Création du cluster Proxmox sur `10.202.175.10`, résolution des deux blocages de jonction du 2ᵉ nœud (sauvegarde `.zst` et suppression temporaire des VMs existantes, puis renommage en `pve2` + mise à jour de `/etc/hosts`), jonction validée (`TASK OK`) et restauration des VMs.

---

#### ayrox — 10/12/2026 à 11:55
Configuration du troisième hyperviseur:
installation du l’hyperviseur proxmox.
Changement du nom à vpe3
Ajout au cluster
Ajout des vm
Activation de Vlan aware 
Application des Vnets

![IMG_7558.jpg](images/1580538566734254162_0_IMG_7558.jpg)

![IMG_7559.jpg](images/1580538566734254162_1_IMG_7559.jpg)

![IMG_7560.jpg](images/1580538566734254162_2_IMG_7560.jpg)

![IMG_7561.jpg](images/1580538566734254162_3_IMG_7561.jpg)

![IMG_7562.jpg](images/1580538566734254162_4_IMG_7562.jpg)

![IMG_7563.jpg](images/1580538566734254162_5_IMG_7563.jpg)

![IMG_7564.jpg](images/1580538566734254162_6_IMG_7564.jpg)

![IMG_7565.jpg](images/1580538566734254162_7_IMG_7565.jpg)

> **Commentaire technique :** Intégration d'un 3ᵉ nœud Proxmox (`pve3` / noté `vpe3`) au cluster (permettant de garantir le quorum à 3 votes), déploiement des VMs et application de la configuration réseau (*VLAN aware* + VNets).

---

### 4.2 Piste A — Hyper-V : Clustering de basculement et Haute Disponibilité (HA)

#### Manywordz402 — 10/12/2026 à 09:49 — 10:52
Pour mettre en place cluster sur hyperV : Installer l'outil dans le gestionnaire puis on fais la config et les test en choissant le bon nom des serveurs

On doit faire configurer un rôle une fois l'outil installer et bien mettre les deux hypervieseur à relier puis vérifier sur l'autre hyperviseurs si c'est bon

Ensuite on peut créer des rôles dans le gestion des rôles avec ordinateur virtuel et on choisit quel VM on vuet qu'elle soit en haute disponibilité

![image.png](images/1580522476264493180_0_image.png)

> **Commentaire technique :** Installation de la fonctionnalité de clustering de basculement sous Windows Server / Hyper-V, validation de la liaison entre les deux nœuds et configuration des rôles *Ordinateur virtuel* pour assurer la Haute Disponibilité des VMs.
```[cite: 4, 5]
# Journal technique fusionné — SAÉ 3D04

## Jour 1 — 07/12/2026

### Manywordz402 — 07/12/2026 à 14:24

Comment config un nouveau mot de passe sur idrac de dell :

> **commentaire IA :** Démarrage de la prise en main de l'interface d'administration à distance (iDRAC) du serveur Dell.

---

### Manywordz402 — 07/12/2026 à 14:24

![image.png](images/1579488664621285567_0_image.png)

> **commentaire IA :** Capture de la page de connexion web de l'interface iDRAC.

---

### Manywordz402 — 07/12/2026 à 14:24

on se connecte avec root et calvin

> **commentaire IA :** Connexion initiale à l'iDRAC avec les identifiants constructeur par défaut.

---

### ayrox — 07/12/2026 à 14:24

Configuration de iDRAC

![IMG_7471.jpg](images/1579488743310753905_0_IMG_7471.jpg)

![IMG_7472.jpg](images/1579488743310753905_1_IMG_7472.jpg)

![IMG_7476.jpg](images/1579488743310753905_2_IMG_7476.jpg)

![IMG_7477.jpg](images/1579488743310753905_3_IMG_7477.jpg)

![IMG_7478.jpg](images/1579488743310753905_4_IMG_7478.jpg)

![IMG_7479.jpg](images/1579488743310753905_5_IMG_7479.jpg)

> **commentaire IA :** Paramétrage réseau initial de l'iDRAC directement depuis le BIOS/console du serveur physique pour le rendre joignable sur le réseau.

---

### Manywordz402 — 07/12/2026 à 14:24

Pour des questions de sécurité on change le mot de passe

![image.png](images/1579488756153716766_0_image.png)

> **commentaire IA :** Sécurisation de l'accès iDRAC en remplaçant le mot de passe par défaut.

---

### ayrox — 07/12/2026 à 14:26

Configuration de iDRAC sur les serveurs

![IMG_7471.jpg](images/1579489242353238067_0_IMG_7471.jpg)

![IMG_7472.jpg](images/1579489242353238067_1_IMG_7472.jpg)

![IMG_7476.jpg](images/1579489242353238067_2_IMG_7476.jpg)

![IMG_7477.jpg](images/1579489242353238067_3_IMG_7477.jpg)

![IMG_7478.jpg](images/1579489242353238067_4_IMG_7478.jpg)

![IMG_7479.jpg](images/1579489242353238067_5_IMG_7479.jpg)

> **commentaire IA :** Finalisation et vérification de la configuration réseau iDRAC sur les deux serveurs Dell PowerEdge R6515.

---

### Manywordz402 — 07/12/2026 à 14:26

Comment config idrac

et quoi mettre

> **commentaire IA :** Vérification des paramètres IP à renseigner pour l'interface d'administration iDRAC.

---

### Manywordz402 — 07/12/2026 à 15:04

Problème de composant sur le serveur en .17

![image.png](images/1579498944675848322_0_image.png)

> **commentaire IA :** Détection d'une alerte matérielle critique sur le tableau de bord iDRAC du serveur .17.

---

### Manywordz402 — 07/12/2026 à 15:22

![image.png](images/1579503455507320882_0_image.png)

problème de redondance ou de détection de carte SD, investigation en cours ...

> **commentaire IA :** Diagnostic de la panne : les deux cartes SD internes (module IDSDM) sont défectueuses et inutilisables pour installer l'OS.

---

### Manywordz402 — 07/12/2026 à 15:33

POur avoir le RAID Controller on lance le serveur on va faire f2 et device settings puis raid controller

![image.png](images/1579506139765276723_0_image.png)

> **commentaire IA :** Ouverture de l'utilitaire du contrôleur RAID matériel (PERC) via le BIOS pour utiliser les disques physiques du serveur à la place des cartes SD.

---

### Manywordz402 — 07/12/2026 à 15:38

Dans configuration management, après avoir clear l'ancienne config (uniquement si elle n'est plus utilisé) on peut créer un nouveau disque . Bien choisir le RAID

![image.png](images/1579507340942770237_0_image.png)

> **commentaire IA :** Suppression de l'ancienne configuration RAID laissée par un groupe précédent afin de repartir sur un stockage vierge.

---

### Manywordz402 — 07/12/2026 à 15:40

eNSUITE dès que tout s'est rempli automatiquement on appui sur create virtual disk tout en haut

> **commentaire IA :** Création d'un nouveau volume disque virtuel sur les disques physiques du serveur pour accueillir le système.

---

### Manywordz402 — 07/12/2026 à 16:38

Pour installer un OS avec la console virtuelle on clique en haut sur média virtuel, on choisi cd/dvd si c'est une iso puis on map, puis après on ouvrira le boot manager et on fait une install normale comme sur un pc

> **commentaire IA :** Montage à distance de l'image ISO d'installation via le média virtuel de l'iDRAC pour démarrer l'installation de l'hyperviseur.

---

### Manywordz402 — 07/12/2026 à 17:08

CONFIGURATION CARTE RESEAU WINDOWS SERVER

![image.png](images/1579530013055910069_0_image.png)

> **commentaire IA :** Ouverture des connexions réseau de Windows Server pour repérer les interfaces physiques actives.

---

### Manywordz402 — 07/12/2026 à 17:17 — 17:18

J'ai configurer dans windows pour voir quel est la bonne interface à 10 Gb/s avec la commande Get-NetAdapter

ensuite j'ai configurer la bonne qui était slot 1 port 1

Puis je vérifie avec ipconfig

> **commentaire IA :** Identification de la carte réseau 10 Gb/s câblée (SLOT 1 Port 1), configuration de son IP statique et contrôle de la connectivité.

---

### ayrox — 07/12/2026 à 17:21

Configuration de Proxmox via la carte SD

![IMG_7483.jpg](images/1579533202304016456_0_IMG_7483.jpg)

![IMG_7491.jpg](images/1579533202304016456_1_IMG_7491.jpg)

![IMG_7492.jpg](images/1579533202304016456_2_IMG_7492.jpg)

![IMG_7493.jpg](images/1579533202304016456_3_IMG_7493.jpg)

![IMG_7495.jpg](images/1579533202304016456_4_IMG_7495.jpg)

![IMG_7496.jpg](images/1579533202304016456_5_IMG_7496.jpg)

![IMG_7497.jpg](images/1579533202304016456_6_IMG_7497.jpg)

![IMG_7499.jpg](images/1579533202304016456_7_IMG_7499.jpg)

> **commentaire IA :** Installation pas à pas de l'hyperviseur Proxmox VE sur le second serveur Dell (choix du disque, réseau et mot de passe).

---

### ayrox — 07/12/2026 à 17:30

![IMG_7500.jpg](images/1579535534857130157_0_IMG_7500.jpg)

On a modifier l’adresse du DNS car on s’était trompé

> **commentaire IA :** Correction de l'adresse du serveur DNS dans Proxmox VE pour rétablir la résolution de noms sur le réseau.

---

### Manywordz402 — 07/12/2026 à 17:54

installation hyper v sur windows server (laisser cocher pour features, migration on laisse désactiver et défault stores on s'en fout. Puis on clique sur la case dans confirmation puis on peut installer

![image.png](images/1579541661548019886_0_image.png)

![image.png](images/1579541661548019886_1_image.png)

![image.png](images/1579541661548019886_2_image.png)

![image.png](images/1579541661548019886_3_image.png)

![image.png](images/1579541661548019886_4_image.png)

> **commentaire IA :** Installation du rôle Hyper-V sur Windows Server afin d'activer la virtualisation sur le premier serveur.

---

## Jour 2 — 08/12/2026

### Manywordz402 — 08/12/2026 à 08:08

VM dans hyper v, avec les différentes options

![image.png](images/1579756580327661608_0_image.png)

Tous les settings, un peu comme sur virtualbox

![image.png](images/1579756629174521877_0_image.png)

> **commentaire IA :** Création et configuration matérielle des premières machines virtuelles (CPU, mémoire, disque, réseau) dans Hyper-V.

---

### Manywordz402 — 08/12/2026 à 08:29 — 08:30

Activer virtualisation imbriquée sur windows server :

ça doit renvoyer true et modifier vmname en fonction du nom de la vm

![image.png](images/1579762131987861545_0_image.png)

> **commentaire IA :** Activation de la virtualisation imbriquée en PowerShell pour permettre de faire tourner un hyperviseur à l'intérieur d'une VM.

---

### Manywordz402 — 08/12/2026 à 09:24

faut mettre host dans proxmox pour virtualisation imbriquée

![image.png](images/1579775619691184138_0_image.png)

> **commentaire IA :** Réglage du processeur des VMs sur le mode « host » dans Proxmox VE pour exposer les extensions matérielles de virtualisation aux VMs imbriquées.

---

### Manywordz402 — 08/12/2026 à 09:41

pour les vm windows sur proxmox il faut un pilote qui s'appel virtio-win, pour l'ajouter il faut l'importer comme les autres iso et puis on rajoute un lecteur cd/dvd lors de l'installe et on injecte des pilotes avc le menu de gauche de proxmox

> **commentaire IA :** Montage de l'ISO des pilotes VirtIO afin que Windows reconnaisse les disques et cartes réseau virtuels de Proxmox.

---

### Manywordz402 — 08/12/2026 à 11:01

on voit que sur proxmox c'est pas fait pour windows car on a pleins de problèmes avec les pilotes faut mettre une iso

c chiant de con

> **commentaire IA :** Constat terrain pour le comparatif : installer une VM Windows sous Proxmox demande l'ajout manuel de pilotes supplémentaires, contrairement à Hyper-V.

---

### Manywordz402 — 08/12/2026 à 17:06

Rajouter la règle parefeu par défault sur toutes les machines windows pour éviter que ça bloque les ping pour les test

> **commentaire IA :** Autorisation des requêtes ping (ICMPv4) dans le pare-feu Windows pour pouvoir tester la connectivité réseau entre les VMs.

---

### Manywordz402 — 08/12/2026 à 17:45

mise en place d'un tunnel fait avec deux vm

passerelle sur chaque hyperviseur

méthode plus simple d'après gemini

> **commentaire IA :** Premier essai d'interconnexion réseau entre Proxmox et Hyper-V via des VMs passerelles (abandonné ensuite au profit de clusters homogènes plus propres).

---

## Jour 3 — 09/12/2026

### ayrox — 09/12/2026 à 11:23

Création hyperviseur 1 et 2 sur le serveur principal

![IMG_7510.jpg](images/1580168103231365225_0_IMG_7510.jpg)

![IMG_7511.jpg](images/1580168103231365225_1_IMG_7511.jpg)

![IMG_7512.jpg](images/1580168103231365225_2_IMG_7512.jpg)

![IMG_7513.jpg](images/1580168103231365225_3_IMG_7513.jpg)

> **commentaire IA :** Déploiement de deux nœuds Proxmox imbriqués sur le serveur principal afin de monter un cluster de test multi-nœuds.

---

### ayrox — 09/12/2026 à 11:24

Création des vm dans les hyperviseur 1linux et une Windows

![IMG_7515.jpg](images/1580168193849163887_0_IMG_7515.jpg)

![IMG_7516.jpg](images/1580168193849163887_1_IMG_7516.jpg)

> **commentaire IA :** Création des VMs invitées de test (une Linux et une Windows) à l'intérieur des hyperviseurs imbriqués.

---

### Manywordz402 — 09/12/2026 à 17:07 — 17:14

migration à chaud

Hyper 1 :

![image.png](images/1580254512936132700_0_image.png)

![image.png](images/1580254562248429628_0_image.png)

![image.png](images/1580254703856517273_0_image.png)

![image.png](images/1580256377677422692_0_image.png)

![image.png](images/1580256423097540841_0_image.png)

> **commentaire IA :** Configuration et exécution de la migration à chaud (Live Migration) d'une VM entre les deux nœuds Hyper-V grâce au domaine Active Directory et au stockage partagé SMB.

---

### Manywordz402 — 09/12/2026 à 17:44

https://youtu.be/pdj5pPhguMA

Migration à chaud d'un vm linux en ping d'un noeud hyper v à un autre

> **commentaire IA :** Preuve vidéo du transfert à chaud d'une VM Linux d'un nœud Hyper-V vers l'autre pendant un ping continu, prouvant l'absence d'interruption de service.

---

### ayrox — 09/12/2026 à 18:19

Amélioration du stockage pour résoudre le problème sur les deux hyperviseur

![IMG_7527.jpg](images/1580272595729911912_0_IMG_7527.jpg)

> **commentaire IA :** Ajustement de la configuration du stockage sur les deux nœuds Proxmox pour permettre le partage de ressources au sein du cluster.

---

### ayrox — 09/12/2026 à 18:19

Création de la zone puis création des vnet puis apply

![IMG_7528.jpg](images/1580272688944119950_0_IMG_7528.jpg)

![IMG_7529.jpg](images/1580272688944119950_1_IMG_7529.jpg)

> **commentaire IA :** Mise en place de la segmentation réseau via le module SDN de Proxmox (création d'une zone et de réseaux virtuels isolés VNet).

---

### ayrox — 09/12/2026 à 18:50

Liaison entre les carte réseau des vm et les vnet pour appliquer l’isolation.
Activation de la règle permettant l’entrée des paquet ICMPv4 sur les machines Windows.
Test validé via les screen de pings qui prouve que l’isolation entre les VNet fonctionne.

![IMG_7530.jpg](images/1580280609115480114_0_IMG_7530.jpg)

![IMG_7531.jpg](images/1580280609115480114_1_IMG_7531.jpg)

![IMG_7537.jpg](images/1580280609115480114_2_IMG_7537.jpg)

![IMG_7538.jpg](images/1580280609115480114_3_IMG_7538.jpg)

![IMG_7540.jpg](images/1580280609115480114_4_IMG_7540.jpg)

![IMG_7541.jpg](images/1580280609115480114_5_IMG_7541.jpg)

> **commentaire IA :** Rattachement des cartes réseau des VMs aux VNets et validation par tests de ping que les machines d'un même segment communiquent tout en restant isolées des autres réseaux.
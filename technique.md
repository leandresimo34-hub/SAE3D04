# Export du salon #commandes

### Manywordz402 — 07/12/2026 à 14:24

Comment config un nouveau mot de passe sur idrac de dell :

---

### Manywordz402 — 07/12/2026 à 14:24

![image.png](images/1579488664621285567_0_image.png)

---

### Manywordz402 — 07/12/2026 à 14:24

on se connecte avec root et calvin

---

### Manywordz402 — 07/12/2026 à 14:24

Pour des questions de sécurité on change le mot de passe

![image.png](images/1579488756153716766_0_image.png)

---

### ayrox — 07/12/2026 à 14:26

Configuration de iDRAC sur les serveurs

![IMG_7471.jpg](images/1579489242353238067_0_IMG_7471.jpg)

![IMG_7472.jpg](images/1579489242353238067_1_IMG_7472.jpg)

![IMG_7476.jpg](images/1579489242353238067_2_IMG_7476.jpg)

![IMG_7477.jpg](images/1579489242353238067_3_IMG_7477.jpg)

![IMG_7478.jpg](images/1579489242353238067_4_IMG_7478.jpg)

![IMG_7479.jpg](images/1579489242353238067_5_IMG_7479.jpg)

---

### Manywordz402 — 07/12/2026 à 14:26

Comment config idrac

---

### Manywordz402 — 07/12/2026 à 14:26

et quoi mettre

---

### Manywordz402 — 07/12/2026 à 15:04

Problème de composant sur le serveur en .17

![image.png](images/1579498944675848322_0_image.png)

---

### Manywordz402 — 07/12/2026 à 15:22

![image.png](images/1579503455507320882_0_image.png)

---

### Manywordz402 — 07/12/2026 à 15:22

problème de redondance ou de détection de carte SD, investigation en cours ...

---

### Manywordz402 — 07/12/2026 à 15:33

POur avoir le RAID Controller on lance le serveur on va faire f2 et device settings puis raid controller

![image.png](images/1579506139765276723_0_image.png)

---

### Manywordz402 — 07/12/2026 à 15:38

Dans configuration management, après avoir clear l'ancienne config (uniquement si elle n'est plus utilisé) on peut créer un nouveau disque . Bien choisir le RAID

![image.png](images/1579507340942770237_0_image.png)

---

### Manywordz402 — 07/12/2026 à 15:40

eNSUITE dès que tout s'est rempli automatiquement on appui sur create virtual disk tout en haut

---

### Manywordz402 — 07/12/2026 à 16:38

Pour installer un OS avec la console virtuelle on clique en haut sur média virtuel, on choisi cd/dvd si c'est une iso puis on map, puis après on ouvrira le boot manager et on fait une install normale comme sur un pc

---

### Manywordz402 — 07/12/2026 à 17:08

CONFIGURATION CARTE RESEAU WINDOWS SERVER

![image.png](images/1579530013055910069_0_image.png)

---

### Manywordz402 — 07/12/2026 à 17:17

J'ai configurer dans windows pour voir quel est la bonne interface à 10 Gb/s avec la commande Get-NetAdapter

---

### Manywordz402 — 07/12/2026 à 17:18

ensuite j'ai configurer la bonne qui était slot 1 port 1

---

### Manywordz402 — 07/12/2026 à 17:18

Puis je vérifie avec ipconfig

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

---

### ayrox — 07/12/2026 à 17:30

![IMG_7500.jpg](images/1579535534857130157_0_IMG_7500.jpg)

---

### ayrox — 07/12/2026 à 17:30

On a modifier l’adresse du DNS car on s’était trompé

---

### Manywordz402 — 07/12/2026 à 17:54

installation hyper v sur windows server (laisser cocher pour features, migration on laisse désactiver et défault stores on s'en fout. Puis on clique sur la case dans confirmation puis on peut installer

![image.png](images/1579541661548019886_0_image.png)

![image.png](images/1579541661548019886_1_image.png)

![image.png](images/1579541661548019886_2_image.png)

![image.png](images/1579541661548019886_3_image.png)

![image.png](images/1579541661548019886_4_image.png)

---

### Manywordz402 — 08/12/2026 à 08:29

Activer virtualisation imbriquée sur windows server :

---

### Manywordz402 — 08/12/2026 à 08:30

ça doit renvoyer true et modifier vmname en fonction du nom de la vm

![image.png](images/1579762131987861545_0_image.png)

---

### Manywordz402 — 08/12/2026 à 09:24

faut mettre host dans proxmox pour virtualisation imbriquée

![image.png](images/1579775619691184138_0_image.png)

---

### Manywordz402 — 08/12/2026 à 09:41

pour les vm windows sur proxmox il faut un pilote qui s'appel virtio-win, pour l'ajouter il faut l'importer comme les autres iso et puis on rajoute un lecteur cd/dvd lors de l'installe et on injecte des pilotes avc le menu de gauche de proxmox

---

### Manywordz402 — 08/12/2026 à 11:01

on voit que sur proxmox c'est pas fait pour windows car on a pleins de problèmes avec les pilotes faut mettre une iso

---

### Manywordz402 — 08/12/2026 à 11:01

c chiant de con

---

### Manywordz402 — 08/12/2026 à 17:06

Rajouter la règle parefeu par défault sur toutes les machines windows pour éviter que ça bloque les ping pour les test

---

### Manywordz402 — 08/12/2026 à 17:45

mise en place d'un tunnel fait avec deux vm

---

### Manywordz402 — 08/12/2026 à 17:45

passerelle sur chaque hyperviseur

---

### Manywordz402 — 08/12/2026 à 17:45

méthode plus simple d'après gemini

---

### Manywordz402 — 09/12/2026 à 17:07

migration à chaud

---

### Manywordz402 — 09/12/2026 à 17:07

Hyper 1  :

---

### Manywordz402 — 09/12/2026 à 17:07

![image.png](images/1580254512936132700_0_image.png)

---

### Manywordz402 — 09/12/2026 à 17:07

![image.png](images/1580254562248429628_0_image.png)

---

### Manywordz402 — 09/12/2026 à 17:08

![image.png](images/1580254703856517273_0_image.png)

---

### Manywordz402 — 09/12/2026 à 17:14

![image.png](images/1580256377677422692_0_image.png)

---

### Manywordz402 — 09/12/2026 à 17:14

![image.png](images/1580256423097540841_0_image.png)

---

### Manywordz402 — 09/12/2026 à 17:44

https://youtu.be/pdj5pPhguMA

---

### Manywordz402 — 09/12/2026 à 17:44

Migration à chaud d'un vm linux en ping d'un noeud hyper v à un autre

---

### ayrox — 09/12/2026 à 18:19

Amélioration du stockage pour résoudre le problème sur les deux hyperviseur

![IMG_7527.jpg](images/1580272595729911912_0_IMG_7527.jpg)

---

### ayrox — 09/12/2026 à 18:19

Création de la zone puis création des vnet puis apply

![IMG_7528.jpg](images/1580272688944119950_0_IMG_7528.jpg)

![IMG_7529.jpg](images/1580272688944119950_1_IMG_7529.jpg)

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

---

### ayrox — 10/12/2026 à 09:39

Création du cluster sur le 1ᵉʳ hyperviseur enfant (10.202.175.10) : initialisation du cluster dans Datacenter > Cluster et copie des informations de jonction.

![IMG_7544.jpg](images/1580504318593728613_0_IMG_7544.jpg)

![IMG_7545.jpg](images/1580504318593728613_1_IMG_7545.jpg)

---

### ayrox — 10/12/2026 à 09:42

Erreur this host already contains virtual guests : le 2ᵉ nœud hébergeait déjà des VMs (allumées). Correction : sauvegarde des VMs en .zst dans local > Backups, puis suppression des VMs sur le 2ᵉ nœud.

![IMG_7546.jpg](images/1580505065150619769_0_IMG_7546.jpg)

![IMG_7547.jpg](images/1580505065150619769_1_IMG_7547.jpg)

![IMG_7552.jpg](images/1580505065150619769_2_IMG_7552.jpg)

![IMG_7549.jpg](images/1580505065150619769_3_IMG_7549.jpg)

---

### ayrox — 10/12/2026 à 09:44

Erreur can't add existing node 'pve' : les deux nœuds avaient le même nom d'hôte pve. Correction : renommage du 2ᵉ nœud en pve2 (hostnamectl set-hostname pve2), mise à jour de /etc/hosts (10.202.175.11 pve.iutbeziers.fr pve2) et redémarrage (reboot).

![IMG_7553.jpg](images/1580505456269332484_0_IMG_7553.jpg)

---

### ayrox — 10/12/2026 à 09:45

Validation de la jonction et restauration : relance de Join Cluster avec les infos à jour et le mot de passe root de 10.202.175.10 (TASK OK), puis restauration des VMs depuis les sauvegardes .zst.

![IMG_7550.jpg](images/1580505832603259043_0_IMG_7550.jpg)

![IMG_7555.jpg](images/1580505832603259043_1_IMG_7555.jpg)

![IMG_7554.jpg](images/1580505832603259043_2_IMG_7554.jpg)

---

### Manywordz402 — 10/12/2026 à 09:49

Pour mettre en place cluster sur hyperV : Installer l'outil dans le gestionnaire puis on fais la config et les test en choissant le bon nom des serveurs

---

### ayrox — 10/12/2026 à 09:56

Mise en place de Vlan aware sur les hyperviseurs et validation de son application. (envoyer en décalé, à placer avant la configuration de la zone et des VNets, le 9/12/26)

![IMG_7521.jpg](images/1580508611090845726_0_IMG_7521.jpg)

![IMG_7522.jpg](images/1580508611090845726_1_IMG_7522.jpg)

![IMG_7523.jpg](images/1580508611090845726_2_IMG_7523.jpg)

![IMG_7524.jpg](images/1580508611090845726_3_IMG_7524.jpg)

---

### ayrox — 10/12/2026 à 09:59

Création de deux hyperviseur enfant (décalage temporel à placer après la création de l’hyperviseur parent, le 9/12/26)

![IMG_7510.jpg](images/1580509320498512024_0_IMG_7510.jpg)

![IMG_7511.jpg](images/1580509320498512024_1_IMG_7511.jpg)

![IMG_7512.jpg](images/1580509320498512024_2_IMG_7512.jpg)

![IMG_7513.jpg](images/1580509320498512024_3_IMG_7513.jpg)

---

### ayrox — 10/12/2026 à 10:01

Création de 4 VM -> deux Windows et deux debian-> 1 de chaque sur chaque hyperviseur enfant.
(Décalage temporel à placer après la création des hyperviseurs enfant, le 9/12/26)

![IMG_7515.jpg](images/1580509859332231248_0_IMG_7515.jpg)

![IMG_7516.jpg](images/1580509859332231248_1_IMG_7516.jpg)

---

### Manywordz402 — 10/12/2026 à 10:47

On doit faire configurer un rôle une fois l'outil installer et bien mettre les deux hypervieseur à relier puis vérifier sur l'autre hyperviseurs si c'est bon

---

### Manywordz402 — 10/12/2026 à 10:52

Ensuite on peut créer des rôles dans le gestion des rôles avec ordinateur virtuel et on choisit quel VM on vuet qu'elle soit en haute disponibilité

---

### Manywordz402 — 10/12/2026 à 10:52

![image.png](images/1580522476264493180_0_image.png)

---

### ayrox — 10/12/2026 à 11:55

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

---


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

---

## Jour 5 — 14/12/2026 : Tests de Haute Disponibilité, stockage partagé NFS, sauvegardes automatiques et SDN

### 5.1 Piste A — Hyper-V : Validation de la HA, sauvegardes Windows Server et déploiement SDN

#### Manywordz402 — 14/12/2026 à 08:42 — 08:45
Drainage des rôles de hyper1 vers hyper2 :

![image.png](images/1581939472243892335_0_image.png)

![image.png](images/1581939527470284901_0_image.png)

![image.png](images/1581939564832890980_0_image.png)

![image.png](images/1581939611293323264_0_image.png)

![image.png](images/1581939652259217520_0_image.png)

![image.png](images/1581939894350119022_0_image.png)

![image.png](images/1581939966961909801_0_image.png)

![image.png](images/1581940008619741264_0_image.png)

![image.png](images/1581940228631957575_0_image.png)

> **Commentaire technique :** Test de bascule planifiée (*Drain Roles*) des machines virtuelles de `HYPER1` vers `HYPER2` dans le Gestionnaire du cluster de basculement.

---

#### Manywordz402 — 14/12/2026 à 08:49 — 09:02
Réduire le délai d'isolation de 240 secondes à 15 secondes en powershell

```powershell
Get-ClusterResource | Where-Object {$_.ResourceType -like "*Witness*"}
(Get-Cluster).ResiliencyDefaultPeriod = 15
```

(CEST DEUX COMMANDES DIFFERENTES)

Simulation de panne electrique :

![image.png](images/1581944072447201370_0_image.png)

![image.png](images/1581944112641212517_0_image.png)

![image.png](images/1581944199258050634_0_image.png)

![image.png](images/1581944344514928681_0_image.png)

![image.png](images/1581944407178084412_0_image.png)

> **Commentaire technique :** Vérification du témoin de quorum, réduction du délai d'isolation du cluster (`ResiliencyDefaultPeriod`) de 240 s à 15 s et validation du redémarrage automatique des VMs sur `HYPER2` lors d'une coupure brutale de `HYPER1`.

---

#### Manywordz402 — 14/12/2026 à 09:20 — 09:38
Mise en place de backup automatique sur hyper v :

Installation sur chaque hyperviseur du système de backup windows server dans le powershell avec cette commande : 

```powershell
Install-WindowsFeature Windows-Server-Backup
```

appuyer sur windows r et mettre ceci : wbadmin.msc

![Capture_decran_2026-12-14_092456.png](images/1581953468321759297_0_Capture_decran_2026-12-14_092456.png)

![Capture_decran_2026-12-14_092518.png](images/1581953468321759297_1_Capture_decran_2026-12-14_092518.png)

![Capture_decran_2026-12-14_092643.png](images/1581953468321759297_2_Capture_decran_2026-12-14_092643.png)

![Capture_decran_2026-12-14_092710.png](images/1581953468321759297_3_Capture_decran_2026-12-14_092710.png)

![Capture_decran_2026-12-14_093025.png](images/1581953468321759297_4_Capture_decran_2026-12-14_093025.png)

> **Commentaire technique :** Installation de la fonctionnalité *Sauvegarde Windows Server* (`Windows-Server-Backup`), planification des sauvegardes automatiques via `wbadmin.msc` et validation par restauration d'une VM de test.

---

#### Manywordz402 — 14/12/2026 à 14:37 — 15:00
SDN HyperV :

![image.png](images/1582028645587877978_0_image.png)

![image.png](images/1582034163257843712_0_image.png)

```powershell
# ==============================================================================
# 1. SUR NC01 — Jonction au domaine sae.local et ouverture du Ping
# ==============================================================================
Add-Computer -DomainName "sae.local" -NewName "NC01" -Credential "SAE\Administrator" -Restart

# -> Exécuter la ligne suivante APRÈS le redémarrage de NC01 :
New-NetFirewallRule -DisplayName "Ping ICMPv4" -Direction Inbound -Protocol ICMPv4 -IcmpType 8 -Action Allow


# ==============================================================================
# 2. SUR LE CONTRÔLEUR DE DOMAINE (10.202.175.19) — Groupes AD & SPN Kerberos
# ==============================================================================
New-ADGroup -Name "NC_Management" -GroupScope Global -GroupCategory Security
New-ADGroup -Name "NC_Clients" -GroupScope Global -GroupCategory Security

Add-ADGroupMember -Identity "NC_Management" -Members "Administrator"
Add-ADGroupMember -Identity "NC_Clients" -Members "Administrator","HYPER1$","HYPER2$","NC01$"

setspn -S HTTP/NC01.sae.local NC01


# ==============================================================================
# 3. SUR NC01 — Rôle SDN, Certificat SSL & Déploiement Network Controller
# ==============================================================================
Install-WindowsFeature -Name NetworkController -IncludeManagementTools

$Cert = New-SelfSignedCertificate -Subject "CN=NC01.sae.local" -DnsName "NC01.sae.local","NC01" -KeyExportPolicy Exportable -KeySpec KeyExchange -KeyLength 2048 -CertStoreLocation "Cert:\LocalMachine\My"
Export-Certificate -Cert $Cert -FilePath "C:\NC01.cer"
Import-Certificate -FilePath "C:\NC01.cer" -CertStoreLocation "Cert:\LocalMachine\Root"

$Node = New-NetworkControllerNodeObject -Name "NC01" -Server "NC01.sae.local" -FaultDomain "fd:/NC01" -RestInterface "Ethernet"
Install-NetworkControllerCluster -Node @($Node) -ClusterAuthentication Kerberos -ManagementSecurityGroup "SAE\NC_Management"
Install-NetworkController -Node @($Node) -ClientAuthentication Kerberos -ClientSecurityGroup "SAE\NC_Clients" -ServerCertificate $Cert -RestName "NC01.sae.local"


# ==============================================================================
# 4. VÉRIFICATION & TEST DE L'API REST HTTPS
# ==============================================================================
# -> Sur NC01 : contrôler l'état du cluster et du service SDN
Get-NetworkControllerCluster
Get-NetworkController

# -> Sur le serveur physique (10.202.175.19) ou HYPER1 : approuver le certificat et tester l'API
Import-Certificate -FilePath "\\NC01\C$\NC01.cer" -CertStoreLocation "Cert:\LocalMachine\Root"
Invoke-RestMethod -Uri "[https://NC01.sae.local/networking/v1/logicalNetworks](https://NC01.sae.local/networking/v1/logicalNetworks)" -UseDefaultCredentials
```

> **Commentaire technique :** Déploiement du contrôleur réseau SDN Microsoft (`Network Controller` sur `NC01` avec groupes AD, SPN Kerberos, certificat SSL et API REST HTTPS), suivi de l'abandon de l'encapsulation complète sur les hôtes Hyper-V en raison de la complexité de mise en œuvre en laboratoire par rapport au SDN natif de Proxmox.

---

### 5.2 Piste B — Proxmox VE : Stockage partagé NFS, Haute Disponibilité et sauvegardes automatiques

#### ayrox — 14/12/2026 à 11:56
Création d’une vm de test

![IMG_7609.jpg](images/1581988151088386048_0_IMG_7609.jpg)

> **Commentaire technique :** Déploiement d'une machine virtuelle de test supplémentaire sur le 3ᵉ hyperviseur du cluster Proxmox.

---

#### ayrox — 14/12/2026 à 14:49 — 15:17
Création d’un stockage partagé NFS

![IMG_7627.jpg](images/1582031765261000755_0_IMG_7627.jpg)

![IMG_7619.jpg](images/1582031765261000755_1_IMG_7619.jpg)

![IMG_7620.jpg](images/1582031765261000755_2_IMG_7620.jpg)

![IMG_7621.jpg](images/1582031765261000755_3_IMG_7621.jpg)

![IMG_7622.jpg](images/1582031765261000755_4_IMG_7622.jpg)

Vérification que tous les hyperviseur enfant on accès au serveur NFS

![IMG_7623.jpg](images/1582031814028034119_0_IMG_7623.jpg)

![IMG_7624.jpg](images/1582031814028034119_1_IMG_7624.jpg)

![IMG_7625.jpg](images/1582031814028034119_2_IMG_7625.jpg)

Insertion d’un serveur de stockage partagé dans le cluster

![IMG_7626.jpg](images/1582031925047074847_0_IMG_7626.jpg)

Validation du serveur de stockage partagé NFS

![IMG_7628.jpg](images/1582032369337245768_0_IMG_7628.jpg)

Transfert de chaque Hard disk vers le serveur NFS pour migration à chaud et HA

![IMG_7629.jpg](images/1582035762852003982_0_IMG_7629.jpg)

![IMG_7630.jpg](images/1582035762852003982_1_IMG_7630.jpg)

![IMG_7631.jpg](images/1582035762852003982_2_IMG_7631.jpg)

Application de chaque VMs au HA

![IMG_7632.jpg](images/1582038906805817517_0_IMG_7632.jpg)

> **Commentaire technique :** Déploiement d'un serveur de stockage partagé NFS, montage au niveau `Datacenter > Storage`, migration à chaud des disques virtuels de toutes les VMs vers le partage NFS et activation de la Haute Disponibilité (`Datacenter > HA`) sur l'ensemble des VMs du cluster.

---

#### ayrox — 14/12/2026 à 16:41 — 17:15
Preuve du fonctionnement en vidéo sur le tel de Evan

Création d’un serveur NFS de backup comme précédemment voir screen précédent si besoin.

![IMG_7635.jpg](images/1582068441127461045_0_IMG_7635.jpg)

Création du système de backup et application sur les VMs. Ajout d’un limite de 2jour de backup max.
Preuve en vidéo sur téléphone de Evan

![IMG_7636.jpg](images/1582068643590701097_0_IMG_7636.jpg)

![IMG_7639.jpg](images/1582068643590701097_1_IMG_7639.jpg)

> **Commentaire technique :** Validation vidéo de la Haute Disponibilité Proxmox, ajout d'un second stockage NFS dédié aux sauvegardes et configuration d'une tâche de sauvegarde automatique centralisée avec rétention limitée à 2 jours.

---

## Jour 6 — 15/12/2026 : Segmentation VLAN (Hyper-V), services d'infrastructure (DNS, DHCP) et pare-feu OPNsense (Proxmox VE)

### 6.1 Piste A — Hyper-V : Segmentation VLAN (Trunk) et déploiement des services DNS et DHCP

#### Manywordz402 — 15/12/2026 à 09:56 — 13:56
VLAN sur hyperv :

![image.png](images/1582320433179664434_0_image.png)

Créations d'un switch virtuel entre deux VLAN. Adresse IP fixe VM. Isolation avec VLAN ID et switch trunk créer entre les deux hyperviseurs imbriqué permettant la communication des petites VM de même VLAN entre elles

> **Commentaire technique :** Configuration de la segmentation VLAN sous Hyper-V (attribution d'un `VLAN ID` sur les cartes réseau des VMs invitées, adressage IP statique et mise en place d'un commutateur virtuel en mode *Trunk* entre les deux hyperviseurs imbriqués pour assurer le cloisonnement et la communication inter-hôtes par VLAN).

---

#### Manywordz402 — 15/12/2026 à 14:57
DNS sur hyperV :

![image.png](images/1582396121714528279_0_image.png)

![image.png](images/1582396162210791555_0_image.png)

![image.png](images/1582396193210896444_0_image.png)

> **Commentaire technique :** Déploiement et paramétrage du service DNS au sein de l'environnement Hyper-V.

---

#### Manywordz402 — 15/12/2026 à 15:31 — 15:32
DHCP sur HyperV:

![image.png](images/1582404696344109177_0_image.png)

![image.png](images/1582404913374171296_0_image.png)

> **Commentaire technique :** Installation et configuration du rôle DHCP sous Hyper-V afin d'automatiser la distribution des configurations IP aux machines virtuelles.

---

### 6.2 Piste B — Proxmox VE : Déploiement des services DHCP, DNS et pare-feu/routeur OPNsense

#### ayrox — 15/12/2026 à 14:28
Création d’une VM pour le futur DHCP

![IMG_7642.jpg](images/1582388833083727943_0_IMG_7642.jpg)

![IMG_7643.jpg](images/1582388833083727943_1_IMG_7643.jpg)

![IMG_7644.jpg](images/1582388833083727943_2_IMG_7644.jpg)

> **Commentaire technique :** Création et préparation d'une machine virtuelle dédiée au service DHCP sur l'infrastructure Proxmox VE.

---

#### ayrox — 15/12/2026 à 14:28
Création d’une vm et configuration du DNS sur la VM

![IMG_7646.jpg](images/1582389004249202819_0_IMG_7646.jpg)

![IMG_7647.jpg](images/1582389004249202819_1_IMG_7647.jpg)

![IMG_7648.jpg](images/1582389004249202819_2_IMG_7648.jpg)

![IMG_7649.jpg](images/1582389004249202819_3_IMG_7649.jpg)

![IMG_7651.jpg](images/1582389004249202819_4_IMG_7651.jpg)

> **Commentaire technique :** Déploiement d'une machine virtuelle dédiée et configuration du serveur DNS au sein du cluster Proxmox VE.

---

#### ayrox — 15/12/2026 à 14:29 — 17:46
Création d’une VM OPNsense pour pouvoir accéder à son interface web

![IMG_7652.jpg](images/1582389254255022232_0_IMG_7652.jpg)

![IMG_7653.jpg](images/1582389254255022232_1_IMG_7653.jpg)

![IMG_7654.jpg](images/1582389254255022232_2_IMG_7654.jpg)

![IMG_7655.jpg](images/1582389254255022232_3_IMG_7655.jpg)

![IMG_7656.jpg](images/1582389254255022232_4_IMG_7656.jpg)

Configuration OPNsense

![IMG_7657.jpg](images/1582438704683946126_0_IMG_7657.jpg)

![IMG_7658.jpg](images/1582438704683946126_1_IMG_7658.jpg)

![IMG_7659.jpg](images/1582438704683946126_2_IMG_7659.jpg)

> **Commentaire technique :** Déploiement d'une machine virtuelle pare-feu/routeur **OPNsense** sur Proxmox VE, activation de l'accès à son interface d'administration web et configuration réseau initiale pour superviser et filtrer les flux entre segments.

---

## Jour 7 — 16/12/2026 : Pare-feu/NAT inter-VLAN, redondance OPNsense, validation DHCP et annuaires (AD / LDAP)

### 7.1 Piste A — Hyper-V : Filtrage pare-feu/NAT et déploiement de l'annuaire Active Directory (VLAN 10)

#### Manywordz402 — 16/12/2026 à 09:18
Configuration des vlan et Firewall et nat

![IMG_0067.jpg](images/1582673294711328819_0_IMG_0067.jpg)

![IMG_0068.jpg](images/1582673294711328819_1_IMG_0068.jpg)

![IMG_0069.jpg](images/1582673294711328819_2_IMG_0069.jpg)

![IMG_0070.jpg](images/1582673294711328819_3_IMG_0070.jpg)

> **Commentaire technique :** Paramétrage du routage entre VLANs, des règles de filtrage pare-feu et de la traduction d'adresses (NAT) pour encadrer les flux réseau au sein de l'infrastructure Hyper-V.

---

#### Manywordz402 — 16/12/2026 à 11:37 — 15:26
Pour créer un annuaire faut juste créer un autre hyperv dans un des hyper viseur et refaire un AD

sauf que cet hyperviseur reste dans un vlan

dans notre cas le 10

Capture d’écran fonctionnalité ad avec annuaire

![IMG_0071.jpg](images/1582765697828790416_0_IMG_0071.jpg)

On voit le pc connecté est bien sûr l’interface de gestion de l’active directory

> **Commentaire technique :** Déploiement d'un contrôleur de domaine Active Directory isolé au sein du **VLAN 10** et validation de l'annuaire par la jonction et l'affichage d'un poste client dans la console d'administration Active Directory.

---

### 7.2 Piste B — Proxmox VE : Routage, redondance OPNsense, DHCP et annuaire LDAP

#### ayrox — 16/12/2026 à 11:12
Config du routeur et test de ping

![IMG_7666.jpg](images/1582701854507270196_0_IMG_7666.jpg)

![IMG_7667.jpg](images/1582701854507270196_1_IMG_7667.jpg)

![IMG_7669.jpg](images/1582701854507270196_2_IMG_7669.jpg)

![IMG_7673.jpg](images/1582701854507270196_3_IMG_7673.jpg)

![IMG_7674.jpg](images/1582701854507270196_4_IMG_7674.jpg)

![IMG_7675.jpg](images/1582701854507270196_5_IMG_7675.jpg)

![IMG_7676.jpg](images/1582701854507270196_6_IMG_7676.jpg)

Config de OPNsense pour de la redondance si le routeur lache ou autre

![IMG_7677.jpg](images/1582701931237875734_0_IMG_7677.jpg)

![IMG_7678.jpg](images/1582701931237875734_1_IMG_7678.jpg)

> **Commentaire technique :** Finalisation du routage inter-VLAN avec validation par tests `ping` et mise en place de la haute disponibilité/redondance sur **OPNsense** afin d'assurer la continuité du routage en cas de défaillance du routeur principal.

---

#### ayrox — 16/12/2026 à 11:42
Config du DHCP est test sur une machine

![IMG_7681.jpg](images/1582709582764183683_0_IMG_7681.jpg)

![IMG_7682.jpg](images/1582709582764183683_1_IMG_7682.jpg)

![IMG_7683.jpg](images/1582709582764183683_2_IMG_7683.jpg)

![IMG_7684.jpg](images/1582709582764183683_3_IMG_7684.jpg)

![IMG_7685.jpg](images/1582709582764183683_4_IMG_7685.jpg)

> **Commentaire technique :** Configuration de l'étendue DHCP et validation de la distribution automatique d'adresse IP sur une machine cliente.

---

#### ayrox — 16/12/2026 à 14:22 — 14:46
Création annuaire ldap

![IMG_7686.jpg](images/1582749847084073172_0_IMG_7686.jpg)

![IMG_7687.jpg](images/1582749847084073172_1_IMG_7687.jpg)

![IMG_7688.jpg](images/1582749847084073172_2_IMG_7688.jpg)

![IMG_7689.jpg](images/1582749847084073172_3_IMG_7689.jpg)

Configuration annuaire côté client test avec jdupont

![IMG_7690.jpg](images/1582755865721831565_0_IMG_7690.jpg)

![IMG_7691.jpg](images/1582755865721831565_1_IMG_7691.jpg)

![IMG_7692.jpg](images/1582755865721831565_2_IMG_7692.jpg)

![IMG_7693.jpg](images/1582755865721831565_3_IMG_7693.jpg)

> **Commentaire technique :** Déploiement et paramétrage d'un serveur d'annuaire **LDAP** sous Proxmox VE, suivis de la configuration de l'authentification côté client et de la validation avec le compte utilisateur `jdupont`.
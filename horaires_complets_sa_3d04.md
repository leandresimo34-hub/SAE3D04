# Relevé chronologique des horaires — SAÉ 3D04

## 07/12/2026
* **09h00 - 12h00** *(Léandre — 3h00)* : Création des fichiers, lecture des consignes, mise en place du planning, discussions sur la répartition des tâches.
* **10h00 - 11h00** *(Evan — 1h00)* : Étude des outils iLO / iDRAC, comparaison des différences, choix du plus adapté et documentation sur l'installation.
* **14h00 - 15h00** *(Evan et Léandre — 1h00)* : Mise en place d'iDRAC.
* **15h00 - 15h30** *(Evan — 0h30)* : Création de la grille de comparaison de base permettant l'évaluation des hyperviseurs.
* **15h00 - 18h00** *(Léandre — 3h00)* : Installation et réglage des disques durs avec Windows Server sur le serveur `.17`.
* **15h30 - 16h00** *(Evan — 0h30)* : Recherches sur les VLANs et le SDN.
* **16h00 - 18h00** *(Evan — 2h00)* : Installation de l'ISO Proxmox sur le serveur `.18`.

## 08/12/2026
* **08h00 - 11h00** *(Léandre — 3h00)* : Installation d'une VM Debian et Windows 10 sur chaque hyperviseur et vérification de la virtualisation imbriquée des VMs.
* **11h00 - 12h00** *(Léandre — 1h00)* : Renseignements sur le stockage partagé.
* **14h00 - 15h00** *(Léandre — 1h00)* : Choix final des hyperviseurs à tester (ajout de Xen et de Red Hat selon le temps disponible) et mise au propre de la grille de comparaison.
* **15h00 - 15h30** *(Léandre — 0h30)* : Mise en place d'un plan réseau pour créer les VLANs entre les serveurs.
* **15h30 - 18h00** *(Léandre — 2h30)* : Travail sur les VLANs et le SDN sur les serveurs pour permettre aux machines virtuelles de communiquer entre elles.
  * *Résolution d'incident (16h29)* : Continuité entre les deux serveurs (ping aller mais pas le retour côté Proxmox) résolue par l'ajout d'une règle de pare-feu Windows : `New-NetFirewallRule -DisplayName "Autoriser Ping ICMPv4" -Direction Inbound -Protocol ICMPv4 -IcmpType 8 -Action Allow`.

## 09/12/2026
* **08h00 - 09h00** *(Léandre et Evan — 1h00)* : Point d'étape et réorientation de la direction de la SAÉ pour repartir sur de bonnes bases.
* **09h00 - 12h00** *(Léandre — 3h00)* : Création des VMs imbriquées dans Hyper-V.
* **09h00 - 12h00** *(Evan — 3h00)* : Création des VMs imbriquées dans Proxmox.
* **14h00 - 15h00** *(Léandre — 1h00)* : Fin de configuration de toutes les VMs sur Hyper-V.
* **14h00 - 19h00** *(Evan — 5h00)* : Création des VLANs, gestion du SDN et paramétrage des adresses IP statiques des VMs.
* **15h00 - 18h15** *(Léandre — 3h15)* : Configuration des hyperviseurs pour mettre en place les VLANs, Active Directory, stockage partagé et migration à chaud sur Hyper-V.

## 10/12/2026
* **08h00 - 09h00** *(Léandre — 1h00)* : Mise en place du dépôt GitHub.
* **08h00 - 10h00** *(Evan — 2h00)* : Configuration des clusters sur Proxmox.
* **09h00 - 09h30** *(Léandre — 0h30)* : Transfert des images et commandes du Discord vers GitHub (mise en place d'un bot Discord permettant de récupérer les salons directement en Markdown).
* **09h30 - 12h00** *(Léandre — 2h30)* : Mise en place des clusters sur Hyper-V.
* **10h00 - 11h00** *(Evan — 1h00)* : Migration à chaud sous Proxmox.
* **11h00 - 12h00** *(Evan — 1h00)* : Création d'un troisième hyperviseur Proxmox.

## 14/12/2026
* **08h00 - 08h37** *(Léandre — 0h37)* : Fin de la configuration de la haute disponibilité sur l'hyperviseur imbriqué n°2.
* **08h00 - 09h00** *(Evan — 1h00)* : Configuration des VMs de l'hyperviseur 3.
* **08h37 - 09h15** *(Léandre — 0h38)* : Tests finaux de haute disponibilité (migration dynamique manuelle et basculement automatique en cas de crash d'un hyperviseur).
* **09h00 - 12h00** *(Evan — 3h00)* : Stockage partagé et migration à chaud via serveur NFS.
* **09h15 - 11h30** *(Léandre — 2h15)* : Mise en place des sauvegardes automatiques sur chaque hyperviseur avec Sauvegarde Windows Server.
* **11h30 - 12h00** *(Léandre — 0h30)* : Début de la mise en place du SDN.
* **14h00 - 16h00** *(Evan — 2h00)* : Déplacement de l'ensemble des disques durs des VMs sur le stockage partagé.
* **14h00 - 17h00** *(Léandre — 3h00)* : Poursuite de la mise en place du SDN.
* **16h30 - 17h00** *(Evan — 0h30)* : Création d'un serveur NFS pour enregistrer des sauvegardes automatiques des VMs.
* **17h00 - 18h00** *(Léandre — 1h00)* : Abandon du SDN (trop complexe et instable sur Hyper-V) et remise en état des dégâts sur l'infrastructure suite aux manipulations SDN.
# Journal d'activité — Léandre (SAÉ 3D04)

## 07/12/2026
* **09h00 - 12h00** *(3h00)* : Création des fichiers, lecture des consignes, mise en place du planning et répartition des rôles.
* **14h00 - 15h00** *(1h00 — en binôme avec Evan)* : Mise en place d'iDRAC.
* **15h00 - 18h00** *(3h00)* : Installation et réglage des disques durs avec Windows Server sur le serveur `.17`.

## 08/12/2026
* **08h00 - 11h00** *(3h00)* : Installation d'une VM Debian et d'une VM Windows 10 sur chaque hyperviseur et vérification de la virtualisation imbriquée des VMs.
* **11h00 - 12h00** *(1h00)* : Renseignements sur le stockage partagé.
* **14h00 - 15h00** *(1h00)* : Choix final des hyperviseurs à tester (ajout de Xen et de Red Hat selon le temps disponible) et mise au propre de la grille de comparaison.
* **15h00 - 15h30** *(0h30)* : Mise en place d'un plan réseau pour la création des VLANs entre les serveurs.
* **15h30 - 18h00** *(2h30)* : Travail sur les VLANs et le SDN sur les serveurs pour permettre aux machines virtuelles de communiquer entre elles.
  * **Résolution d'incident (16h29)** : Problème de continuité entre les deux serveurs (ping aller fonctionnel mais pas de retour côté Proxmox).
  * **Solution appliquée** : Ajout d'une règle de pare-feu Windows autorisant le ping ICMPv4 entrant :
    ```powershell
    New-NetFirewallRule -DisplayName "Autoriser Ping ICMPv4" -Direction Inbound -Protocol ICMPv4 -IcmpType 8 -Action Allow
    ```

## 09/12/2026
* **08h00 - 09h00** *(1h00 — en binôme avec Evan)* : Point d'étape et réorientation de l'architecture pour repartir sur de bonnes bases conformément aux objectifs de la SAÉ.
* **09h00 - 12h00** *(3h00)* : Création des VMs imbriquées dans Hyper-V.
* **14h00 - 15h00** *(1h00)* : Fin de configuration de l'ensemble des VMs sur Hyper-V.
* **15h00 - 18h15** *(3h15)* : Configuration des hyperviseurs imbriqués sous **Hyper-V** (mise en place des VLANs, Active Directory, stockage partagé et migration à chaud).

## 10/12/2026
* **08h00 - 09h00** *(1h00)* : Mise en place du dépôt GitHub.
* **09h00 - 09h30** *(0h30)* : Transfert des images et commandes du Discord vers GitHub et mise en place d'un bot Discord permettant de récupérer les salons directement en Markdown.
* **09h30 - 12h00** *(2h30)* : Mise en place des clusters sur Hyper-V.

## 14/12/2026
* **08h00 - 08h37** *(0h37)* : Finalisation de la configuration de la haute disponibilité sur le second hyperviseur imbriqué (`HYPER2`).
* **08h37 - 09h15** *(0h38)* : Tests finaux de haute disponibilité (migration dynamique planifiée et bascule automatique en cas de panne d'un hyperviseur).
* **09h15 - 11h30** *(2h15)* : Mise en place des sauvegardes automatiques sur chaque hyperviseur avec l'outil Sauvegarde Windows Server (`wbadmin`).
* **11h30 - 12h00** *(0h30)* : Début de mise en place du SDN sous Hyper-V.
* **14h00 - 17h00** *(3h00)* : Poursuite de la mise en place du SDN sous Hyper-V (*Network Controller*).
* **17h00 - 18h00** *(1h00)* : Abandon du SDN (trop complexe à maintenir sur Hyper-V en laboratoire) et remise en état de l'infrastructure suite aux manipulations SDN.

## 15/12/2026
* **09h30 - 09h50** *(0h20)* : Résolution d'un incident d'infrastructure (interruption du trafic ping dans les VLANs).
* **09h50 - 12h00** *(2h10)* : Mise en place des VLANs sous Hyper-V.
* **13h50 - 14h30** *(0h40)* : Suite de la mise en place des VLANs.
* **14h30 - 15h00** *(0h30)* : Configuration du service DNS sur Active Directory.
* **15h00 - 17h42** *(2h42)* : Mise en place du serveur DHCP sur le VLAN 10 sous Hyper-V.

## 16/12/2026
* **08h00 - 09h30** *(1h30)* : Configuration du pare-feu.
* **09h30 - 12h00** *(2h30)* : Création de l'annuaire.
* **14h00 - 16h46** *(2h46)* : Finalisation des tests de l'annuaire et remplissage de la grille de comparaison pour Hyper-V.
* **16h46 - 18h00** *(1h14)* : Rédaction du rapport.

## 18/12/2026
* **08h00 - 12h00** *(4h00)* : Rédaction du rapport.
* **14h00 - 18h00** *(4h00)* : Rédaction et finalisation du rapport.

---

* **Total cumulé (Léandre) :** **57h37** (dont **2h00** en binôme avec Evan).

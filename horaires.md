# Export du salon #horaires

### Manywordz402 — 07/12/2026 à 09:34

07/12/2026

---

### Manywordz402 — 07/12/2026 à 09:35

Léandre : 9h-12h : Créations des fichiers, lecture des consignes, mise en place du planning, discutions sur qui va faire quoi

---

### ayrox — 07/12/2026 à 10:25

Evan : 10h-11h : Comprendre les Outils ILO/IDRAC, Comprendre les différences, choisir le plus adapté et se renseigner sur l'installation

---

### ayrox — 07/12/2026 à 15:01

Evan et Léandre : 14h - 15h : Mise en place de iDRAC

---

### Manywordz402 — 07/12/2026 à 15:02

Léandre : 15h  - 18h : Installation et réglage des disques dur avec windows server sur le server .17

---

### ayrox — 07/12/2026 à 15:02

Evan : 15h-15h30 : Faire la grille de comparaison de base permettant l'évaluation des hyperviseurs

---

### ayrox — 07/12/2026 à 15:23

Evan : 15h30-16h : Se renseigner sur les Vlans et SDN

---

### ayrox — 07/12/2026 à 16:57

Evan : 16h - 18h : Installer l'iso Proxmox sur le serveur .18

---

### Manywordz402 — 08/12/2026 à 08:41

08/12/2026 :

---

### Manywordz402 — 08/12/2026 à 08:42

Léandre : 8h-11h: Installation d'une vm debian et windows 10 (finalement) sur chaque hyperviseur et vérification imbrications des vm

---

### Manywordz402 — 08/12/2026 à 11:02

Léandre : 11h-12h : Renseignement sur le stockage partagé

---

### Manywordz402 — 08/12/2026 à 14:42

Léandre : 14h-15h : choix final des hyperviseurs à tester (rajout de XEN et de Red Hat (si on a le temps)) et mise au propre de la grille de comparaison

---

### Manywordz402 — 08/12/2026 à 15:10

Léandre 15h-15h30 : Mise en place d'un plan du réseau pour créer les vlan entre les serveurs.

---

### Manywordz402 — 08/12/2026 à 15:27

Léandre 15h30-18h00 : Travail sur les VLAN, SDN sur les serveurs pour que les machines virtuelles réussissent à communiquer entre-elles

---

### Manywordz402 — 08/12/2026 à 16:29

- Résolution de continuité entre les deux serveurs (ping aller mais pas le retour côté proxmox)
Solution : Règle pare-feu windows : ça a marché 
Commande : New-NetFirewallRule -DisplayName "Autoriser Ping ICMPv4" -Direction Inbound -Protocol ICMPv4 -IcmpType 8 -Action Allow

---

### Manywordz402 — 09/12/2026 à 08:58

09/12/2026

---

### Manywordz402 — 09/12/2026 à 08:59

Léandre et évan : 8h-9h : On s'était trompé sur la direction de la SAE, on a réfléchit on repart sur de bonnes bases

---

### Manywordz402 — 09/12/2026 à 09:00

Léandre : 9h-12h: Création des VM imbriqué dans HyperV

---

### ayrox — 09/12/2026 à 11:15

Evan : 9h-12h Création des VM imbriqué dans Proxmox

---

### ayrox — 09/12/2026 à 14:03

Evan : 14h-19h Création des Vlans, la gestion du SDN et les parametrage d’IP statique des VMs

---

### Manywordz402 — 09/12/2026 à 14:04

Léandre : 14h-15h : Fin de config de toutes les VM sur Hyper V

---

### Manywordz402 — 09/12/2026 à 15:04

Léandre 15h-18h15 : Configurations des superviseurs pour mettre en place les VLAN, AD, Stockage partagé et migration à chaud SUR HYPERV

---

### ayrox — 10/12/2026 à 08:09

10/12/26 
Evan : 8h-10h : Configuration des clusters sur Proxmox

---

### Manywordz402 — 10/12/2026 à 08:12

Léandre : 8h-9h : Mise en place du github

---

### Manywordz402 — 10/12/2026 à 08:58

Léandre 9h-9h30: Transfert des images et commandes du discord vers github (mise en place d'un bot discord qui permet de récupérer les channels en md direct)

---

### Manywordz402 — 10/12/2026 à 09:35

9h30 - 12h : Mise en place des clusters sur hyperV

---

### ayrox — 10/12/2026 à 09:52

Evan : 10h-11h : Migration à chaud proxmox

---

### ayrox — 10/12/2026 à 11:30

Evan : 11h-12h : Création d'un troisième Hyperviseur Proxmox

---


# Réseaux — Cours

Ce cours couvre tout le thème « réseaux » : l'adressage IP et le routage, avec les protocoles RIP et OSPF. Il reprend le programme officiel et les deux cours du prof (`tnsi-reseaux.pdf` et `tnsi-routage.pdf`).

**Comment l'utiliser :**
- chaque partie donne l'essentiel, puis **un exemple corrigé** ;
- les exemples sont **différents des exercices** du prof ;
- chaque partie se termine par un encadré **📌 À retenir**.

**Plan :**
1. Les bases : le binaire (en partant de zéro)
2. Le réseau et ses appareils
3. L'adressage IPv4
4. Les adresses particulières : boucle locale, adresses privées, NAT
5. Le routage
6. Le protocole RIP
7. Le protocole OSPF
8. Le modèle en couches et le client/serveur

---
## 1. Les bases : le binaire

Toute la partie sur les adresses IP repose sur le **binaire**. Cette partie part de zéro : on n'a besoin de rien savoir avant.

### 1.1 Pourquoi le binaire ?
Un ordinateur ne manipule que des signaux à deux états : le courant passe ou ne passe pas. On note ces deux états **0** et **1**.
Un chiffre qui ne peut valoir que 0 ou 1 s'appelle un **bit** (de l'anglais *binary digit*, « chiffre binaire »).
Pour écrire des nombres plus grands, on met plusieurs bits à la suite, exactement comme on met plusieurs chiffres à la suite en décimal.

### 1.2 D'abord, ce qu'on fait déjà sans y penser : le décimal
En décimal, on utilise 10 chiffres (0 à 9). La **position** d'un chiffre lui donne une valeur :

| position | centaines | dizaines | unités |
|---|---|---|---|
| valeur de la position | 100 | 10 | 1 |
| chiffres de 352 | 3 | 5 | 2 |

352 veut dire 3 × 100 + 5 × 10 + 2 × 1.
Quand on va d'une position à la suivante vers la gauche, la valeur est **multipliée par 10** : 1, 10, 100, 1000…

### 1.3 Le binaire, c'est la même idée avec 2
En binaire, il n'y a que 2 chiffres (0 et 1). Quand on va d'une position à la suivante vers la gauche, la valeur est **multipliée par 2** :

| valeur de la position | 128 | 64 | 32 | 16 | 8 | 4 | 2 | 1 |
|---|---|---|---|---|---|---|---|---|

On part de 1 à droite, puis on double à chaque fois : 1, 2, 4, 8, 16, 32, 64, 128. Ces valeurs s'appellent les **poids** des positions.

Comme chaque chiffre vaut 0 ou 1, un chiffre 1 veut dire « je compte ce poids » et un chiffre 0 veut dire « je ne le compte pas ».

**Exemple : que vaut le nombre binaire 1011 ?**
On place les chiffres sous les poids, en partant de la droite :

| poids | 8 | 4 | 2 | 1 |
|---|---|---|---|---|
| chiffres | 1 | 0 | 1 | 1 |

On additionne les poids sous lesquels il y a un 1 : 8 + 2 + 1 = **11**.
Le nombre binaire 1011 vaut donc 11 en décimal.

**Pour voir comment on compte en binaire**, voici les premiers nombres :

| décimal | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|---|
| binaire | 0 | 1 | 10 | 11 | 100 | 101 | 110 | 111 | 1000 |

C'est comme un compteur kilométrique qui n'aurait que les chiffres 0 et 1 : quand une position est déjà à 1, elle repasse à 0 et on ajoute 1 à la position de gauche.

### 1.4 L'octet
Un **octet**, c'est un groupe de **8 bits**. Les poids d'un octet sont donc :

| poids | 128 | 64 | 32 | 16 | 8 | 4 | 2 | 1 |
|---|---|---|---|---|---|---|---|---|

- Le plus petit octet est 0000 0000, qui vaut **0**.
- Le plus grand octet est 1111 1111. On compte tous les poids : 128 + 64 + 32 + 16 + 8 + 4 + 2 + 1 = **255**.

Un octet vaut donc toujours un nombre entre 0 et 255. C'est pour cela que, dans une adresse IP comme 192.168.1.35, chaque nombre est entre 0 et 255 : chacun est un octet.

On écrit souvent un octet en deux groupes de 4 bits, avec une espace au milieu (1010 1100), uniquement pour le lire plus facilement.

### 1.5 Passer du binaire au décimal
**Méthode :** on écrit les poids au-dessus des bits, puis on additionne les poids qui sont au-dessus d'un 1.

**Exemple 1 : 0110 0101**

| poids | 128 | 64 | 32 | 16 | 8 | 4 | 2 | 1 |
|---|---|---|---|---|---|---|---|---|
| bits | 0 | 1 | 1 | 0 | 0 | 1 | 0 | 1 |

64 + 32 + 4 + 1 = **101**.

**Exemple 2 : 1100 0000**

| poids | 128 | 64 | 32 | 16 | 8 | 4 | 2 | 1 |
|---|---|---|---|---|---|---|---|---|
| bits | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |

128 + 64 = **192**.

### 1.6 Passer du décimal au binaire
**Méthode :** on prend les poids un par un, du plus grand (128) au plus petit (1). Pour chaque poids, on se demande : « est-ce que ce poids rentre dans ce qui me reste ? »
- **oui** → on écrit **1** et on retire le poids de ce qui reste ;
- **non** → on écrit **0** et on ne retire rien.

**Exemple : écrire 172 en binaire.** Au départ, il reste 172.

| poids | est-ce qu'il rentre dans ce qui reste ? | bit | il reste ensuite |
|---|---|---|---|
| 128 | 128 ≤ 172 : oui | 1 | 172 − 128 = 44 |
| 64 | 64 ≤ 44 : non | 0 | 44 |
| 32 | 32 ≤ 44 : oui | 1 | 44 − 32 = 12 |
| 16 | 16 ≤ 12 : non | 0 | 12 |
| 8 | 8 ≤ 12 : oui | 1 | 12 − 8 = 4 |
| 4 | 4 ≤ 4 : oui | 1 | 4 − 4 = 0 |
| 2 | 2 ≤ 0 : non | 0 | 0 |
| 1 | 1 ≤ 0 : non | 0 | 0 |

On lit la colonne « bit » de haut en bas : 172 s'écrit **1010 1100**.
Vérification : 128 + 32 + 8 + 4 = 172. ✔

**Deuxième exemple : écrire 200 en binaire.**

| poids | rentre ? | bit | il reste |
|---|---|---|---|
| 128 | oui | 1 | 72 |
| 64 | oui | 1 | 8 |
| 32 | non | 0 | 8 |
| 16 | non | 0 | 8 |
| 8 | oui | 1 | 0 |
| 4 | non | 0 | 0 |
| 2 | non | 0 | 0 |
| 1 | non | 0 | 0 |

200 s'écrit **1100 1000**. Vérification : 128 + 64 + 8 = 200. ✔

### 1.7 Vérifier avec Python
Python sait faire ces conversions, ce qui permet de vérifier un calcul fait à la main :
- `bin(172)` écrit 172 en binaire. Le résultat commence par `0b`, qui veut juste dire « ceci est du binaire » ;
- `int("10101100", 2)` fait l'inverse : il lit la chaîne comme un nombre écrit en base 2.

```python
print(bin(172))
print(bin(200))
print(int("10101100", 2))
print(int("01100101", 2))
```

Ce que Python affiche :

```text
0b10101100
0b11001000
172
101
```

### 1.8 Combien de valeurs avec n bits ?
- Avec **1 bit**, on peut écrire 2 valeurs : 0 et 1.
- Avec **2 bits**, on peut écrire 4 valeurs : 00, 01, 10, 11.
- Avec **3 bits**, on peut écrire 8 valeurs : 000, 001, 010, 011, 100, 101, 110, 111.

À chaque bit ajouté, le nombre de valeurs **double**. En effet, on peut mettre un 0 ou un 1 devant chacune des valeurs précédentes.
Avec **n bits**, on a donc 2 × 2 × … × 2 (n fois) valeurs. On note ce nombre **$2^n$** (« 2 puissance n »).

| nombre de bits n | 1 | 2 | 3 | 4 | 5 | 8 | 10 | 16 | 32 |
|---|---|---|---|---|---|---|---|---|---|
| nombre de valeurs $2^n$ | 2 | 4 | 8 | 16 | 32 | 256 | 1024 | 65 536 | environ 4,3 milliards |

On retrouve le cas de l'octet : avec 8 bits, il y a $2^8 = 256$ valeurs, de 0 à 255.

C'est **la règle la plus utilisée du chapitre**. Par exemple, s'il reste 5 bits pour numéroter les appareils d'un réseau, on peut écrire $2^5 = 32$ numéros différents.

### 1.9 Le ET logique
Le **ET logique** compare deux bits et donne :
- **1** si les deux bits valent 1 ;
- **0** dans tous les autres cas.

| a | b | a ET b |
|---|---|---|
| 0 | 0 | 0 |
| 0 | 1 | 0 |
| 1 | 0 | 0 |
| 1 | 1 | 1 |

Pour faire le ET de deux octets, on fait le ET **colonne par colonne**, bit par bit.

**Exemple : 172 ET 240**

| | 128 | 64 | 32 | 16 | 8 | 4 | 2 | 1 |
|---|---|---|---|---|---|---|---|---|
| 172 | 1 | 0 | 1 | 0 | 1 | 1 | 0 | 0 |
| 240 | 1 | 1 | 1 | 1 | 0 | 0 | 0 | 0 |
| 172 ET 240 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |

Le résultat est 1010 0000 = 128 + 32 = **160**.

**Ce qu'il faut remarquer dans cet exemple.** Regardons le tableau en deux moitiés.

- **Les 4 colonnes de gauche** (128, 64, 32, 16) : 240 a des 1 partout. Le résultat est 1010, c'est-à-dire **exactement les bits de 172** dans ces colonnes.
  C'est normal, d'après la table du ET : 0 ET 1 = 0 et 1 ET 1 = 1. Quand on fait le ET avec un 1, le bit ne change pas.
- **Les 4 colonnes de droite** (8, 4, 2, 1) : 240 a des 0 partout. Le résultat est 0000, alors que 172 avait 1100 dans ces colonnes.
  C'est normal aussi : 0 ET 0 = 0 et 1 ET 0 = 0. Quand on fait le ET avec un 0, le résultat vaut toujours 0.

Résultat : la moitié gauche de 172 est **conservée**, et sa moitié droite est **effacée** (remplacée par des 0).

**À quoi ça sert ?** Le nombre 240 a joué le rôle d'un **filtre** : ses 1 indiquent les bits qu'on veut garder, et ses 0 les bits qu'on veut effacer. Un tel filtre s'appelle un **masque**.
Dans la partie 3, on utilisera un masque exactement de cette façon : pour garder le début d'une adresse IP (la partie qui identifie le réseau) et effacer la fin.

En Python, le ET bit à bit s'écrit `&` :

```python
print(172 & 240)
```

Ce que Python affiche :

```text
160
```

### 1.10 L'hexadécimal (pour lire une adresse MAC)
L'**hexadécimal** est la base 16 : il utilise 16 chiffres, de 0 à 9 puis A, B, C, D, E et F (A = 10, B = 11, …, F = 15).
- Un chiffre hexadécimal correspond à **4 bits**, car $2^4 = 16$. Par exemple, F = 1111 et 3 = 0011.
- Un octet (8 bits) s'écrit donc avec **2 chiffres hexadécimaux**. Par exemple, `3C` = 0011 1100 = 60.

On s'en sert seulement pour lire les adresses MAC (partie 2), qui s'écrivent comme `3C:52:82:1A:F0:07`. Il y a 6 groupes de 2 chiffres hexadécimaux, donc 6 octets.

### 1.11 Bits, octets et vitesses
- Le symbole **b** veut dire bit, et le symbole **o** veut dire octet. On a **1 o = 8 b**.
  En anglais, octet se dit *byte* et s'écrit B : attention à ne pas confondre b et B.
- Les préfixes : **k** (kilo) = 1000, **M** (méga) = 1 000 000 = $10^6$, **G** (giga) = 1 000 000 000 = $10^9$.
- La **bande passante** d'une liaison est la quantité de données qu'elle peut transporter par seconde. Elle s'écrit en bits par seconde (b/s, Mb/s, Gb/s), ou parfois en octets par seconde (Mo/s).

**Exemples de conversion en bits par seconde :**
- 100 Mb/s = 100 × 1 000 000 = $10^8$ b/s ;
- 2 Gb/s = 2 × 1 000 000 000 = $2 \times 10^9$ b/s ;
- 5 **Mo**/s = 5 × 1 000 000 **octets** par seconde = 5 000 000 × 8 = 40 000 000 b/s = $4 \times 10^7$ b/s. On **multiplie par 8**, car chaque octet contient 8 bits.

> **📌 À retenir**
> - En binaire, les poids d'un octet sont 128, 64, 32, 16, 8, 4, 2, 1. On additionne les poids sous les 1.
> - Décimal → binaire : on prend les poids du plus grand au plus petit (« est-ce qu'il rentre ? »).
> - Un octet vaut entre 0 et 255.
> - Avec n bits, on a $2^n$ valeurs.
> - ET logique : 1 seulement si les deux bits valent 1. Il garde les bits là où il y a des 1.
> - 1 octet = 8 bits. Attention à « o » et à « b » dans les unités.

---
## 2. Le réseau et ses appareils

- Un **réseau local** (LAN) relie des appareils proches : la maison, le lycée, une entreprise.
- Le **réseau étendu** (WAN) relie des réseaux locaux éloignés. Internet est un réseau de réseaux.
- Le **commutateur** (*switch*) relie les appareils **à l'intérieur** d'un réseau local.
- Le **routeur** relie **des réseaux différents** entre eux. Il fait passer les paquets d'un réseau à l'autre.
- Une **interface réseau** est le point de connexion d'un appareil : une prise RJ45, une puce Wi-Fi… Un routeur a plusieurs interfaces, une par réseau auquel il est relié.

Chaque interface a deux adresses :
- une **adresse MAC**, sur **6 octets**, donnée à la fabrication. Exemple : `3C:52:82:1A:F0:07`, écrite en hexadécimal (voir 1.10). Elle sert à l'intérieur du réseau local ;
- une **adresse IP**, donnée par le réseau (souvent automatiquement, par le protocole **DHCP**). Elle sert à trouver l'appareil d'un réseau à l'autre.

Le protocole **ARP** permet de trouver l'adresse MAC qui correspond à une adresse IP dans le réseau local. C'est comme demander à tout le réseau : « qui a l'adresse 192.168.1.20 ? Donne-moi ton adresse MAC ».

> **📌 À retenir**
> - Switch : à l'intérieur d'un réseau local. Routeur : entre plusieurs réseaux.
> - Adresse MAC (6 octets, fixe) ≠ adresse IP (4 octets en IPv4, donnée par le réseau).
> - ARP : adresse IP → adresse MAC. DHCP : donne une adresse IP à un appareil.

---
## 3. L'adressage IPv4

Cette partie se lit dans l'ordre :
- **3.1** pose toutes les définitions, sans calcul ;
- **3.2** explique comment trouver, dans une adresse, la partie réseau et la partie hôte ;
- **3.3** donne la méthode pour chacun des trois calculs qu'on demande toujours sur un réseau ;
- **3.4** applique ces méthodes sur deux exemples complets.

### 3.1 Définitions

Cette section donne, l'une après l'autre, les **6 définitions** à connaître. Pour les illustrer, on utilise le **cas simple** de l'adresse 192.168.1.35/24, où la partie réseau est formée d'octets entiers. Le cas général est expliqué ensuite, en 3.2.

#### Définition 1 : adresse IPv4

Chaque appareil connecté à un réseau reçoit une adresse IP. En IPv4, une adresse est formée de **4 octets**, donc de 4 × 8 = **32 bits**. On l'écrit avec les 4 octets en décimal, séparés par des points : c'est la **notation décimale pointée**. Chaque nombre est entre 0 et 255, puisque c'est un octet (voir 1.4).

| | 1er octet | 2e octet | 3e octet | 4e octet |
|---|---|---|---|---|
| décimal | 192 | 168 | 1 | 35 |
| binaire | 1100 0000 | 1010 1000 | 0000 0001 | 0010 0011 |
| numéros des bits | 1 à 8 | 9 à 16 | 17 à 24 | 25 à 32 |

#### Définition 2 : partie réseau et partie hôte

**Pourquoi une adresse a deux parties ?** Quand un appareil envoie des données, il doit savoir si le destinataire est dans **le même réseau local** que lui. Si oui, il les lui envoie directement. Sinon, il les envoie à la box (ou au routeur), qui les fait suivre. Pour pouvoir le savoir, chaque adresse IP contient deux informations : **le réseau** et **le numéro de l'appareil** dans ce réseau.

Les 32 bits de l'adresse sont donc coupés en deux morceaux :
- la **partie réseau** : ce sont les premiers bits. Elle est **la même pour tous les appareils** du réseau local ;
- la **partie hôte** : ce sont les bits qui restent. Elle est **différente pour chaque appareil** du réseau. (Un appareil connecté s'appelle un **hôte**.)

Deux appareils sont dans le même réseau local si et seulement si leurs adresses ont **la même partie réseau**.

#### Définition 3 : notation /n

Pour savoir où s'arrête la partie réseau et où commence la partie hôte, on écrit **/n** après l'adresse : **n est le nombre de bits de la partie réseau**. La partie hôte a donc **h = 32 − n** bits. Dans la suite, l'endroit où s'arrête la partie réseau et où commence la partie hôte est appelé la **coupure**.
Exemple : dans 192.168.1.35/24, la partie réseau fait 24 bits et la partie hôte fait 32 − 24 = 8 bits.

![Notation /24 : 24 bits de partie réseau, 8 bits de partie hôte](images/notation_n_24.png)

#### Définition 4 : adresse du réseau

C'est l'adresse obtenue en mettant **tous les bits de la partie hôte à 0**. C'est la **première** adresse du réseau, et elle sert de « nom » au réseau. Elle est réservée : on ne peut pas la donner à un appareil.

Exemple dans le cas simple 192.168.1.35/24 : la partie hôte est le dernier octet, 35 = 0010 0011. On met ses 8 bits à 0, et l'adresse du réseau est **192.168.1.0**.

![Adresse du réseau de 192.168.1.35/24](images/adresse_reseau_24.png)

#### Définition 5 : adresse de diffusion

L'adresse de diffusion (en anglais *broadcast*) est l'adresse obtenue en mettant **tous les bits de la partie hôte à 1**. C'est la **dernière** adresse du réseau. Un message envoyé à cette adresse est reçu par **tous les appareils** du réseau. Elle est réservée elle aussi.

Exemple dans le cas simple 192.168.1.35/24 : on met les 8 bits du dernier octet à 1, ce qui donne 1111 1111 = 255. L'adresse de diffusion est **192.168.1.255**.

![Adresse de diffusion de 192.168.1.35/24](images/adresse_diffusion_24.png)

#### Définition 6 : masque de sous-réseau

Le masque de sous-réseau est une autre façon d'indiquer où s'arrête la partie réseau. Il s'écrit comme une adresse IP, en notation décimale pointée. Exemple : **255.255.255.0**.

Pour comprendre comment il indique la partie réseau, il faut l'écrire en binaire : 255.255.255.0 donne 1111 1111 . 1111 1111 . 1111 1111 . 0000 0000. On obtient 24 bits à 1, suivis de 8 bits à 0. Les 1 sont en face de la partie réseau, et les 0 en face de la partie hôte. Ce masque correspond donc à **/24**.

De façon générale, le masque de /n est formé de **n bits à 1, suivis de bits à 0**.

![Le masque de /24 en binaire](images/masque_24.png)

**Les octets d'un masque.** Un masque est fait de n bits à 1, suivis de bits à 0. Quand on le découpe en 4 octets, chaque octet est dans l'un de ces trois cas :
- **l'octet est entièrement dans la zone des 1** : il vaut 1111 1111 = **255** ;
- **l'octet est entièrement dans la zone des 0** : il vaut 0000 0000 = **0** ;
- **l'octet est celui où les 1 s'arrêtent** : il commence par quelques 1, puis il n'y a que des 0. Par exemple, pour /20, le 3e octet est 1111 0000.

Exemple avec /20, octet par octet :

| | 1er octet | 2e octet | 3e octet | 4e octet |
|---|---|---|---|---|
| bits | 1111 1111 | 1111 1111 | 1111 0000 | 0000 0000 |
| décimal | 255 | 255 | 240 | 0 |

Pour trouver la valeur de l'octet où les 1 s'arrêtent, on additionne les poids des positions qui valent 1. Ce sont toujours les premières positions à gauche : 128, puis 64, puis 32… Voici toutes les possibilités, selon le nombre de 1 dans l'octet (de 0 à 8) :

| nombre de 1 | octet | calcul | décimal |
|---|---|---|---|
| 0 | 0000 0000 | | 0 |
| 1 | 1000 0000 | 128 | 128 |
| 2 | 1100 0000 | 128 + 64 | 192 |
| 3 | 1110 0000 | 128 + 64 + 32 | 224 |
| 4 | 1111 0000 | 128 + 64 + 32 + 16 | 240 |
| 5 | 1111 1000 | 240 + 8 | 248 |
| 6 | 1111 1100 | 248 + 4 | 252 |
| 7 | 1111 1110 | 252 + 2 | 254 |
| 8 | 1111 1111 | 254 + 1 | 255 |

Un octet de masque ne peut donc prendre que ces 9 valeurs. Inutile d'apprendre ce tableau par cœur : il suffit de savoir le reconstruire.

Le masque existe parce que les ordinateurs l'utilisent : la commande `ipconfig` (Windows) ou `ip addr` (Linux) affiche souvent le masque plutôt que /n. Il faut donc savoir passer de l'un à l'autre :
- **de /n au masque** : on écrit n bits à 1, puis des 0, et on convertit chaque octet. Un octet plein de 1 vaut 255, et pour l'octet partiellement rempli on utilise le tableau ci-dessus. Exemple : /27 = 24 bits à 1 + 1110 0000, donc 255.255.255.**224** ;
- **du masque à /n** : on compte les bits à 1. Chaque 255 compte 8, et on lit les autres octets dans le tableau ci-dessus. Exemple : 255.255.240.0 donne 8 + 8 + 4 (240 = 1111 0000) = **/20**.

Un masque valide a toujours tous ses 1 d'abord, puis tous ses 0. Un octet de masque ne peut donc valoir qu'une des 9 valeurs du tableau : 0, 128, 192, 224, 240, 248, 252, 254 ou 255.

### 3.2 Partie réseau et partie hôte d'une adresse

#### Cas où n vaut 8, 16 ou 24

Quand n vaut **8, 16 ou 24**, la coupure tombe exactement entre deux octets. On n'a alors pas besoin du binaire : des octets entiers sont dans la partie réseau, et des octets entiers dans la partie hôte.

<img src="images/cas_8.png" alt="192.168.1.35/8" width="60%">

<img src="images/cas_16.png" alt="192.168.1.35/16" width="60%">

<img src="images/cas_24.png" alt="192.168.1.35/24" width="60%">

Avec /24, tous les appareils du réseau ont une adresse qui commence par 192.168.1. Par exemple, 192.168.1.80 est dans le même réseau, mais 192.168.2.7 n'y est pas.

#### Autres valeurs de n

Quand n n'est pas 8, 16 ou 24 (par exemple /27 ou /20), la coupure tombe **à l'intérieur d'un octet** : le début de cet octet est dans la partie réseau, et la fin est dans la partie hôte. On appelle cet octet l'**octet coupé**. C'est le **seul octet qu'il faut écrire en binaire**.

La figure montre la même adresse avec quatre valeurs de n. Pour /8, /16 et /24, la coupure tombe entre deux octets. Pour /27, elle tombe au milieu du 4e octet, qu'il faut alors écrire en binaire.

![La coupure entre partie réseau et partie hôte selon n](images/coupure_selon_n.png)

**Comment trouver l'octet coupé.** On utilise le tableau de l'adresse IPv4 (3.1) : à la fin du 1er octet, on a compté 8 bits ; à la fin du 2e, 16 ; à la fin du 3e, 24 ; à la fin du 4e, 32. On regarde entre quelles valeurs se trouve n :

| n est entre… | octet coupé | octets entièrement réseau | bits réseau dans l'octet coupé |
|---|---|---|---|
| 0 et 8 | 1er | aucun | n |
| 8 et 16 | 2e | le 1er | n − 8 |
| 16 et 24 | 3e | les 2 premiers | n − 16 |
| 24 et 32 | 4e | les 3 premiers | n − 24 |

**Exemple avec /27.** 27 est entre 24 et 32, donc l'octet coupé est le **4e**. Les 3 premiers octets sont entièrement dans la partie réseau, et le 4e octet a 27 − 24 = **3 bits réseau**, suivis de 5 bits hôte.

**Exemple avec /20.** 20 est entre 16 et 24, donc l'octet coupé est le **3e**. Les 2 premiers octets sont entièrement dans la partie réseau. Le 3e octet a 20 − 16 = **4 bits réseau**, suivis de 4 bits hôte. Le 4e octet est entièrement dans la partie hôte.

### 3.3 Méthodes de calcul
Sur un réseau, on demande presque toujours trois calculs :
1. l'adresse du réseau ;
2. l'adresse de diffusion ;
3. le nombre maximal d'appareils.

Pour les deux premiers, on travaille avec **le masque** : il indique, bit par bit, quelle partie de l'adresse est la partie réseau (ses 1) et quelle partie est la partie hôte (ses 0).

#### Étape commune : écrire le masque

- Si l'exercice donne le masque, il n'y a rien à faire.
- Si l'exercice donne /n, on écrit le masque avec n bits à 1 (Définition 6). Exemples : /24 donne 255.255.255.0 ; /27 donne 255.255.255.224 ; /20 donne 255.255.240.0.

On écrit ensuite un tableau avec **l'adresse de l'appareil** (celle donnée dans l'exercice) sur une ligne, et **le masque** juste en dessous, octet sous octet. Par exemple, pour 192.168.100.35/20 :

| | 1er octet | 2e octet | 3e octet | 4e octet |
|---|---|---|---|---|
| adresse de l'appareil | 192 | 168 | 100 | 35 |
| masque | 255 | 255 | 240 | 0 |

Chaque colonne se traite séparément : on regarde la valeur du masque dans cette colonne pour savoir quoi faire de l'octet de l'adresse.

#### Adresse du réseau

Pour chaque colonne du tableau :
1. si le masque vaut **255** (que des 1) : on **recopie** l'octet de l'adresse ;
2. si le masque vaut **0** (que des 0) : on écrit **0** ;
3. si le masque a une **autre valeur** : on écrit les deux octets en binaire, on fait le ET logique (voir 1.9) colonne par colonne, puis on reconvertit le résultat en décimal.

Exemple avec 192.168.100.35/20 : on ajoute une ligne au tableau.

| | 1er octet | 2e octet | 3e octet | 4e octet |
|---|---|---|---|---|
| adresse de l'appareil | 192 | 168 | 100 | 35 |
| masque | 255 | 255 | 240 | 0 |
| adresse du réseau | 192 | 168 | 96 | 0 |

- 1er et 2e octets : le masque vaut 255, on recopie 192 et 168 (cas 1).
- 4e octet : le masque vaut 0, on écrit 0 (cas 2).
- 3e octet : le masque vaut 240, on passe en binaire (cas 3) :

| | binaire |
|---|---|
| 100 | 0110 0100 |
| 240 | 1111 0000 |
| 100 ET 240 | 0110 0000 = 64 + 32 = 96 |

→ L'adresse du réseau est **192.168.96.0**.

#### Adresse de diffusion

On garde la partie réseau et on met tous les bits hôte à **1**. Dans le tableau :
1. si le masque vaut **255** : on **recopie** l'octet de l'adresse ;
2. si le masque vaut **0** : on écrit **255** ;
3. sinon : on écrit l'octet de l'adresse en binaire, on garde les bits réseau et on remplace les bits hôte par des 1.

Exemple avec 192.168.100.35/20 : on ajoute une ligne au tableau.

| | 1er octet | 2e octet | 3e octet | 4e octet |
|---|---|---|---|---|
| adresse de l'appareil | 192 | 168 | 100 | 35 |
| masque | 255 | 255 | 240 | 0 |
| adresse de diffusion | 192 | 168 | 111 | 255 |

- 1er et 2e octets : on recopie 192 et 168 (cas 1).
- 4e octet : le masque vaut 0, on écrit 255 (cas 2).
- 3e octet : le masque vaut 240, on passe en binaire (cas 3) :

Le masque 240 = 1111 0000 indique que les 4 premiers bits de l'octet sont des bits réseau, et les 4 derniers des bits hôte.

| | bits réseau | bits hôte |
|---|---|---|
| 100 en binaire | 0110 | 0100 |
| on garde / on remplace par des 1 | 0110 | 1111 |

0110 1111 = 64 + 32 + 8 + 4 + 2 + 1 = **111**.

→ L'adresse de diffusion est **192.168.111.255**.

#### Nombre d'appareils

1. **Calculer h** = 32 − n. Si on a seulement le masque, n est le nombre de ses bits à 1.
2. **Calculer $2^h$**, le nombre d'adresses du réseau (tableau du 1.8).
3. **Retirer 2** (adresse du réseau et adresse de diffusion).

Exemple avec 192.168.100.35/20 : h = 32 − 20 = 12, donc $2^{12} - 2 = 4096 - 2$ = **4094** appareils.

### 3.4 Exemples corrigés

#### Exemple 1 : 10.1.37.200/27

**La situation.** Un ordinateur a l'adresse **10.1.37.200/27**. On cherche l'adresse du réseau, l'adresse de diffusion et le nombre maximal d'appareils.

**Étape commune : écrire le masque.** /27 donne 27 bits à 1 : trois octets entiers à 1 (24 bits), puis 3 bits à 1 dans le 4e octet, soit 1110 0000 = 224. Le masque est **255.255.255.224**.

**Adresse du réseau.**

| | 1er octet | 2e octet | 3e octet | 4e octet |
|---|---|---|---|---|
| adresse | 10 | 1 | 37 | 200 |
| masque | 255 | 255 | 255 | 224 |
| adresse du réseau | 10 | 1 | 37 | ? |

- En face de 255 : on recopie 10, 1 et 37.
- En face de 224, on fait le ET en binaire :

| | binaire |
|---|---|
| 200 | 1100 1000 |
| 224 | 1110 0000 |
| 200 ET 224 | 1100 0000 = 128 + 64 = 192 |

→ L'adresse du réseau est **10.1.37.192**.

**Adresse de diffusion.**
- En face de 255 : on recopie 10, 1 et 37.
- En face de 224 = 1110 0000 : on recopie les 3 premiers bits de 200 (110), et on met des 1 sur les 5 derniers. On obtient 1101 1111 = 128 + 64 + 16 + 8 + 4 + 2 + 1 = 223.

→ L'adresse de diffusion est **10.1.37.223**.

**Nombre d'appareils.** h = 32 − 27 = 5, donc $2^5 - 2 = 32 - 2$ = **30 appareils**. Les adresses du réseau vont de 10.1.37.192 à 10.1.37.223, et les appareils peuvent utiliser celles de .193 à .222.

#### Exemple 2 : 172.20.150.9, masque 255.255.240.0

**La situation.** Sur un ordinateur, la commande `ipconfig` affiche l'adresse **172.20.150.9** et le masque **255.255.240.0**. On cherche les trois mêmes choses.

**Étape commune : écrire le masque.** Il est donné, il n'y a rien à faire.

**Adresse du réseau.**

| | 1er octet | 2e octet | 3e octet | 4e octet |
|---|---|---|---|---|
| adresse | 172 | 20 | 150 | 9 |
| masque | 255 | 255 | 240 | 0 |
| adresse du réseau | 172 | 20 | ? | 0 |

- En face de 255 : on recopie 172 et 20.
- En face de 0 : on écrit 0.
- En face de 240, on fait le ET en binaire :

| | binaire |
|---|---|
| 150 | 1001 0110 |
| 240 | 1111 0000 |
| 150 ET 240 | 1001 0000 = 128 + 16 = 144 |

→ L'adresse du réseau est **172.20.144.0**.

**Adresse de diffusion.**
- En face de 255 : on recopie 172 et 20.
- En face de 0 : on écrit 255.
- En face de 240 = 1111 0000 : on recopie les 4 premiers bits de 150 (1001), et on met des 1 sur les 4 derniers. On obtient 1001 1111 = 128 + 16 + 8 + 4 + 2 + 1 = 159.

→ L'adresse de diffusion est **172.20.159.255**.

**Nombre d'appareils.** On compte les bits à 1 du masque : 8 + 8 + 4 (240 = 1111 0000) + 0 = 20, donc n = 20. Ensuite h = 32 − 20 = 12, donc $2^{12} - 2 = 4096 - 2$ = **4094 appareils**.

```python
# Vérification avec Python : & fait le ET logique bit à bit
print(200 & 224)    # exemple 1 : 4e octet de l'adresse du réseau
print(150 & 240)    # exemple 2 : 3e octet de l'adresse du réseau
```

Ce que Python affiche :

```text
192
144
```

> **📌 À retenir**
> - Adresse IPv4 = 32 bits = partie réseau (commune au réseau) + partie hôte (propre à chaque appareil).
> - /n = nombre de bits réseau = nombre de 1 du masque. Partie hôte : h = 32 − n bits.
> - Pour calculer, on pose l'adresse au-dessus du masque, octet par octet.
> - Adresse du réseau = adresse ET masque : en face de 255 on recopie, en face de 0 on met 0, sinon ET en binaire.
> - Adresse de diffusion : en face de 255 on recopie, en face de 0 on met 255, sinon bits hôte à 1.
> - Nombre d'appareils : $2^h - 2$.

---
## 4. Les adresses particulières

### Combien d'adresses IPv4 ?
32 bits donnent $2^{32}$ ≈ **4,3 milliards** d'adresses. C'est moins que le nombre d'habitants sur Terre, alors que chacun possède souvent plusieurs appareils. Les adresses IPv4 ne suffisent donc pas.
Il y a deux solutions : les adresses privées avec le NAT (ci-dessous), et **IPv6**, dont les adresses font 128 bits.

### La boucle locale
L'adresse **127.0.0.1** (*localhost*) désigne **l'appareil lui-même**. Elle sert par exemple à tester un serveur web sur son propre ordinateur (voir partie 8).

### Les adresses privées
Trois plages sont réservées aux réseaux privés : `10.0.0.0/8`, `172.16.0.0/12` et `192.168.0.0/16`.
- Ces adresses peuvent être utilisées dans n'importe quelle maison ou entreprise, en même temps.
- Elles ne sont **jamais acheminées sur Internet**.

### Le NAT
La box a deux adresses :
- une adresse **privée** côté maison, par exemple 192.168.1.254 ;
- une adresse **publique** côté Internet.

Quand un appareil de la maison envoie une requête sur Internet, la box **remplace l'adresse privée par son adresse publique** : c'est le **NAT** (*Network Address Translation*). Quand la réponse revient, elle la renvoie au bon appareil.
Résultat : tous les appareils de la maison sortent sur Internet avec **la même adresse publique**.

> **📌 À retenir**
> - $2^{32}$ ≈ 4 milliards d'adresses IPv4 : ce n'est pas assez.
> - 127.0.0.1 = soi-même. 10.x.x.x, 172.16 à 172.31.x.x et 192.168.x.x = adresses privées.
> - NAT : la box remplace l'adresse privée par son adresse publique.

---
## 5. Le routage

Les données circulent en **paquets**. Chaque paquet contient l'adresse IP de l'émetteur et celle du destinataire. Un **routeur** est un appareil branché sur plusieurs réseaux. Quand il reçoit un paquet, il doit décider à qui le transmettre. Pour cela, il consulte sa **table de routage**.

### La table de routage

**Un routeur a une adresse dans chaque réseau.** Sur la figure, le routeur R est branché sur trois réseaux. Il a donc trois adresses, une dans chacun : 10.0.1.1, 10.0.2.1 et 10.0.3.1. Chacune de ces « sorties » du routeur s'appelle une **interface**.

![Le routeur R, ses trois interfaces et ses deux routeurs voisins](images/routeur_et_table.png)

Voici la table de routage de R :

| Destination | Passerelle | Interface |
|---|---|---|
| 10.0.1.0/24 | direct | 10.0.1.1 |
| 10.0.2.0/24 | direct | 10.0.2.1 |
| 10.0.3.0/24 | direct | 10.0.3.1 |
| 20.0.0.0/8 | 10.0.2.2 | 10.0.2.1 |
| 20.30.0.0/16 | 10.0.3.2 | 10.0.3.1 |
| 0.0.0.0/0 | 10.0.3.2 | 10.0.3.1 |

Chaque ligne se lit ainsi : « pour envoyer un paquet vers **destination**, on le donne à **passerelle**, en sortant par **interface** ».
- **Destination** : un réseau, écrit avec /n.
- **Passerelle** : l'adresse du **routeur voisin** à qui on donne le paquet. Ce n'est pas la destination finale : le voisin, à son tour, consultera sa propre table.
- **direct** : la destination est un réseau branché sur le routeur lui-même. Il n'y a pas de voisin à qui passer le paquet : le routeur le remet directement à l'appareil destinataire.
- **Interface** : l'adresse du routeur dans le réseau par lequel le paquet sort.

Exemple : la 4e ligne se lit « pour aller vers 20.0.0.0/8, on donne le paquet à 10.0.2.2 (c'est R2), en sortant par 10.0.2.1 ».

**Retrouver le réseau à partir de la table.** On peut faire le chemin inverse et dessiner le réseau autour du routeur :
1. chaque ligne « direct » donne un réseau branché sur le routeur, avec l'adresse du routeur dans ce réseau (l'interface) ;
2. chaque passerelle est un routeur voisin. Il se trouve dans le même réseau que l'interface de sa ligne : 10.0.2.2 est dans le réseau 10.0.2.0/24, comme 10.0.2.1 ;
3. les autres destinations sont des réseaux plus loin, auxquels on accède par ce voisin.

### Comment le routeur choisit

Quand un paquet arrive, le routeur doit toujours le transmettre. La seule question est : **à qui ?** Pour répondre, il regarde l'adresse de destination du paquet, puis il cherche dans sa table de routage la bonne ligne. Il procède en trois étapes.

**Étape 1 : repérer dans la table les lignes qui conviennent.** Le routeur lit sa table de routage ligne par ligne. Pour chaque ligne, il se demande : « l'adresse du paquet fait-elle partie du réseau de cette ligne ? » On l'a vu en partie 3 : une adresse fait partie d'un réseau si elle a **la même partie réseau**. Et le /n dit quelle est la partie réseau :
- /8 : la partie réseau est le 1er octet ;
- /16 : la partie réseau est formée des 2 premiers octets ;
- /24 : la partie réseau est formée des 3 premiers octets ;
- /32 : la partie réseau est l'adresse entière ;
- /0 : il n'y a pas de partie réseau, donc toutes les adresses en font partie.

Exemple : un paquet pour **20.30.7.1** et la ligne **20.30.0.0/16**. Avec /16, la partie réseau est formée des 2 premiers octets. Pour la ligne, c'est 20.30. Pour le paquet, c'est aussi 20.30. C'est la même : le paquet fait partie de ce réseau, donc la ligne **convient**. Pour un paquet vers 20.31.7.1, la partie réseau serait 20.31 : ce n'est pas la même, donc la ligne **ne convient pas**. Le routeur ne s'en sert pas pour ce paquet.

**Étape 2 : s'il y a plusieurs lignes qui conviennent, prendre celle qui a le n le plus grand.** C'est la ligne la plus précise (on dit le **préfixe le plus long**).

**Étape 3 : envoyer le paquet.** Le routeur donne le paquet à la passerelle de la ligne choisie, en sortant par son interface. Si la passerelle est « direct », il le remet lui-même à l'appareil destinataire.

**La route par défaut.** La ligne 0.0.0.0/0 convient à toutes les adresses, mais avec le plus petit n possible. Elle n'est donc choisie que si aucune autre ligne ne convient. Grâce à elle, le routeur trouve toujours une ligne pour envoyer le paquet.

### Exemple corrigé

Avec la table de R ci-dessus :

**Paquet pour 20.30.7.1**
- 20.0.0.0/8 : on compare le 1er octet, 20 = 20 → correspond.
- 20.30.0.0/16 : on compare 20.30 avec 20.30 → correspond.
- 0.0.0.0/0 → correspond toujours.
- Les lignes 10.0.x.0/24 ne correspondent pas (20 ≠ 10).

Le n le plus grand est 16 : la passerelle est **10.0.3.2** (R3).

**Paquet pour 20.31.7.1**
- 20.0.0.0/8 : 20 = 20 → correspond.
- 20.30.0.0/16 : 20.31 ≠ 20.30 → ne correspond pas.

Il reste /8 et /0. Le n le plus grand est 8 : la passerelle est **10.0.2.2** (R2).

**Paquet pour 10.0.1.40**
- 10.0.1.0/24 : on compare 10.0.1 avec 10.0.1 → correspond.

La passerelle est **direct** : R remet le paquet lui-même à l'ordinateur 10.0.1.40, dans son réseau local.

**Paquet pour 8.8.8.8**
- Aucune ligne ne commence par 8, sauf 0.0.0.0/0 qui correspond toujours.

C'est la route par défaut : la passerelle est **10.0.3.2** (R3), qui mène vers Internet.

### La table de routage d'un ordinateur

Un ordinateur a lui aussi une table de routage, beaucoup plus courte. Voici celle d'un ordinateur d'adresse 192.168.0.12, branché sur une box d'adresse 192.168.0.1 :

| Destination | Passerelle | Interface |
|---|---|---|
| 192.168.0.12/32 | 127.0.0.1 | 127.0.0.1 |
| 127.0.0.0/8 | 127.0.0.1 | 127.0.0.1 |
| 0.0.0.0/0 | 192.168.0.1 | 192.168.0.12 |

- **1re ligne** : /32 veut dire que les 32 bits sont fixés, donc cette « destination » est **une seule adresse** : celle de l'ordinateur lui-même. Un paquet que l'ordinateur s'envoie à lui-même passe par la boucle locale 127.0.0.1 (voir partie 4) : il ne sort pas de la machine.
- **2e ligne** : toutes les adresses qui commencent par 127 désignent la boucle locale.
- **3e ligne** : tout le reste (route par défaut) est donné à la **box**, qui est la passerelle de l'ordinateur. L'interface est l'adresse de l'ordinateur lui-même, 192.168.0.12, puisque c'est par là qu'il sort.

On lit donc dans cette table l'adresse de l'ordinateur (l'interface de la dernière ligne, ou la destination en /32) et l'adresse de la box (la passerelle par défaut).

Les tables peuvent être remplies **à la main** (routage statique) ou **automatiquement** par un protocole de routage (routage dynamique) : c'est le rôle de RIP et d'OSPF.

> **📌 À retenir**
> - Une ligne de table de routage : « pour aller vers destination, donner le paquet à passerelle, en sortant par interface ».
> - Interface = adresse du routeur lui-même dans un réseau. Passerelle = adresse du routeur voisin, dans ce même réseau. « direct » = le réseau est branché sur le routeur.
> - Pour choisir : garder les lignes qui correspondent (/8 → 1 octet, /16 → 2, /24 → 3, /32 → 4), puis prendre le n le plus grand.
> - 0.0.0.0/0 = route par défaut, choisie seulement si rien d'autre ne correspond.
> - /32 = une seule adresse.

---
## 6. Le protocole RIP

### Le principe

**Le besoin.** Dans la partie 5, la table de routage était donnée. Mais qui écrit les lignes des réseaux lointains, comme « pour aller vers 20.0.0.0/8, passer par R2 » ? Le routeur ne peut pas le deviner : ce réseau n'est pas branché sur lui. Dans un grand réseau, les écrire à la main serait trop long, et il faudrait tout corriger à chaque panne. On laisse donc les routeurs **remplir leurs tables eux-mêmes**, en se parlant entre eux. Les règles de cette discussion s'appellent un **protocole de routage**. RIP en est un.

**Comment les routeurs se parlent.**
- Au départ, un routeur ne connaît que les réseaux branchés sur lui (ses lignes « direct »).
- Toutes les 30 secondes, chaque routeur envoie sa table **à ses voisins**.
- Quand un routeur reçoit la table d'un voisin, il apprend de nouvelles destinations : « par ce voisin, je peux atteindre tel réseau ». Il les ajoute à sa table.
- De voisin en voisin, l'information se propage, et au bout d'un moment chaque routeur connaît tous les réseaux. Pourtant, aucun routeur ne voit le réseau en entier : il sait seulement à quel voisin passer le paquet.

**Choisir entre plusieurs chemins : la métrique.** Souvent, on peut atteindre un réseau par plusieurs chemins. Il faut donc un moyen de les comparer. Pour cela, on donne à chaque chemin un nombre qui mesure sa « longueur » : c'est la **métrique**. On choisit le chemin dont la métrique est la plus petite. Avec RIP, la métrique est le **nombre de sauts**, c'est-à-dire le **nombre de routeurs** que le paquet traverse pour atteindre le réseau, en comptant le routeur de départ. Pour un réseau branché directement sur le routeur, la métrique vaut donc **1**. RIP choisit le chemin qui traverse **le moins de routeurs**.

Dans une table RIP, la métrique remplace la colonne Interface : chaque ligne indique la destination, la passerelle et la métrique.

⚠️ **Attention à la convention** : le cours du prof ne précise pas la métrique d'un réseau directement relié. Ce cours utilise **1**, comme le vrai protocole RIP. Certains cours et sujets comptent **0**. La convention est généralement indiquée dans l'énoncé : il faut la vérifier avant de remplir une table. Avec 0, toutes les métriques sont simplement diminuées de 1.

### Les règles de mise à jour
Quand un routeur reçoit la table d'un voisin, pour chaque destination annoncée :
1. destination **inconnue** → on l'ajoute, avec la métrique du voisin **+ 1** et ce voisin comme passerelle ;
2. route **strictement plus courte** (métrique du voisin + 1 < métrique actuelle) → on remplace ;
3. l'annonce vient du routeur qui est **déjà la passerelle vers cette destination** → on actualise la métrique, **même si elle augmente**. *Note : la métrique a pu augmenter à cause d'une panne, par exemple, qui oblige ce voisin à prendre un chemin plus long* ;
4. métrique **16** = destination **inaccessible**. RIP ne gère donc pas les routes de plus de 15 sauts.

### Remplir une table de routage RIP

**Le besoin.** Une fois que les routeurs se sont échangé leurs tables assez longtemps, chaque table est **stabilisée** : elle contient, pour chaque réseau, le chemin avec le moins de sauts. Pour la remplir à la main, on n'a pas besoin de refaire tous les échanges : il suffit de compter les sauts sur le schéma.

On prend ce réseau de 5 routeurs. Les réseaux locaux LA, LC et LE sont branchés sur A, C et E.

![Un réseau de 5 routeurs](images/rip_reseau.png)

**Table de A, une fois stabilisée :**

| Dest. | Passerelle | Métrique |
|---|---|---|
| LA | direct | 1 |
| LC | B | 3 |
| LE | D | 3 |

- **LA** est branché sur A : passerelle « direct », métrique 1.
- **LC** : le chemin le plus court est A → B → C. Il traverse 3 routeurs, donc la métrique vaut 3. Le premier routeur après A est B : c'est la passerelle.
- **LE** : le chemin le plus court est A → D → E. Il traverse 3 routeurs, donc la métrique vaut 3, avec la passerelle D.

Si deux chemins traversent autant de routeurs, les deux réponses sont justes : le routeur garde celui dont il a entendu parler en premier.

**Si une liaison est coupée.** Exemple : la liaison B–C est coupée.

![Liaison B–C coupée](images/rip_coupure.png)

Pour LC, le chemin le plus court devient A → D → E → C, qui traverse 4 routeurs. La ligne LC de A devient « LC | D | 4 ». Les lignes LA et LE ne changent pas, car leurs chemins n'utilisaient pas la liaison B–C.

### Le comptage à l'infini
Si un réseau tombe en panne, deux routeurs peuvent croire chacun que **l'autre** sait encore y aller. À chaque échange, la métrique augmente de 1 (3, 4, 5…) jusqu'à 16. Comme les échanges ont lieu toutes les 30 secondes, cela peut prendre plusieurs minutes. C'est pour cela que 16 sert d'« infini ».

### Avantages et limites
- ✅ Simple, adapté aux **petits réseaux**.
- ❌ Lent à se mettre à jour (on dit qu'il **converge** lentement).
- ❌ Envoie régulièrement les tables entières, ce qui encombre le réseau.
- ❌ Ne regarde **pas la vitesse** des liaisons : une route courte mais lente sera préférée à une route longue mais rapide.

> **📌 À retenir**
> - RIP : métrique = nombre de sauts, on choisit le **moins de sauts**.
> - Les tables se propagent de voisin en voisin. Personne ne voit tout le réseau.
> - Les 4 règles de mise à jour, et 16 = inaccessible.
> - Convention : ici, un réseau directement relié a la métrique 1. Vérifier celle de l'énoncé.

---
## 7. Le protocole OSPF

### Le principe
- Chaque routeur connaît **toute la carte** de sa zone : tous les routeurs, toutes les liaisons et leurs coûts. Cette carte s'appelle la **LSDB** (*Link State DataBase*).
- Pour construire cette carte, chaque routeur annonce ses liaisons et leurs coûts. Ces annonces s'appellent des **LSA** (*Link-State Advertisements*). Ensuite, les routeurs ne s'envoient que les **changements** (une liaison coupée, un coût modifié), et ils les retransmettent immédiatement. OSPF réagit donc vite.
- À partir de la LSDB, chaque routeur calcule lui-même les meilleures routes avec l'**algorithme de Dijkstra**, et en déduit sa **table de routage**. C'est cette table qu'il lit pour acheminer les paquets, comme dans la partie 5. Pour ce calcul, on voit le réseau comme un **graphe** : les routeurs sont les sommets, les liaisons sont les arêtes, et chaque arête porte un nombre, son coût.
- La métrique est le **coût**, et on cherche la route dont la **somme des coûts** est la plus petite.

### Le coût d'une liaison

Le coût est **inversement proportionnel** à la bande passante BP (en bits/s) : plus la liaison est rapide, plus son coût est petit. On le calcule en comparant la liaison à une **bande passante de référence**, souvent 100 Mb/s, c'est-à-dire $10^8$ b/s (c'est le choix du fabricant de routeurs Cisco) :

**coût = $10^8$ / BP**

Le $10^8$ est donc toujours le même : c'est la référence. Seule la BP change d'une liaison à l'autre. Exemples :
- 100 Mb/s = $10^8$ b/s → coût 1 : la liaison est aussi rapide que la référence ;
- 1 Gb/s = $10^9$ b/s → coût 0,1 : elle est 10 fois plus rapide, donc 10 fois moins chère ;
- 10 Mb/s = $10^7$ b/s → coût 10 : elle est 10 fois plus lente, donc 10 fois plus chère.

Avec une autre référence, tous les coûts seraient multipliés par le même nombre, et les meilleures routes resteraient les mêmes. L'énoncé donne toujours la formule à utiliser.

### Exemple corrigé

Un réseau de 5 routeurs. Sur chaque liaison sont indiqués sa bande passante et son coût. Chaque routeur Rx est aussi relié à son propre réseau local Lx.

![Graphe du réseau : bandes passantes et coûts des liaisons](images/ospf_graphe.png)

**Meilleure route de R1 à R5.** Voici plusieurs chemins possibles et leur coût total (la somme des coûts de leurs liaisons) :

| Chemin | Calcul | Coût total |
|---|---|---|
| R1 → R3 → R5 | 1 + 10 | 11 |
| R1 → R2 → R3 → R5 | 0,1 + 0,01 + 10 | 10,11 |
| R1 → R3 → R4 → R5 | 1 + 0,1 + 0,01 | 1,11 |
| R1 → R2 → R4 → R5 | 0,1 + 1 + 0,01 | 1,11 |
| R1 → R2 → R3 → R4 → R5 | 0,1 + 0,01 + 0,1 + 0,01 | **0,22** |

La meilleure route est **R1 → R2 → R3 → R4 → R5**, de coût **0,22**. Elle traverse le plus de routeurs, mais toutes ses liaisons sont rapides.

**Comparaison avec RIP :** RIP choisirait R1 → R3 → R5, qui traverse le moins de routeurs. Cette route coûte pourtant 11, car elle passe par une liaison à 10 Mb/s : elle est 50 fois plus « chère ».

Dans un vrai routeur, ce calcul est fait par l'**algorithme de Dijkstra**, qui trouve le chemin de coût minimal sans avoir à écrire tous les chemins.

**Table de routage OSPF de R3.** Pour chaque réseau Lx, on prend le chemin de coût minimal de R3 jusqu'à Rx :
- la **passerelle** est le premier routeur après R3 sur ce chemin ;
- le **coût** est la somme des coûts des liaisons du chemin.

| Dest. | Chemin | Passerelle | Coût |
|---|---|---|---|
| L1 | R3 → R2 → R1 | R2 | 0,01 + 0,1 = 0,11 |
| L2 | R3 → R2 | R2 | 0,01 |
| L3 | — | direct | 0 |
| L4 | R3 → R4 | R4 | 0,1 |
| L5 | R3 → R4 → R5 | R4 | 0,1 + 0,01 = 0,11 |

- Pour L1, R3 n'utilise pas sa liaison directe avec R1 (coût 1) : le détour par R2 coûte 0,11.
- Pour L5, R3 n'utilise pas sa liaison directe avec R5 (coût 10, à 10 Mb/s) : le détour par R4 coûte 0,11.

⚠️ **Attention à la convention** : le cours du prof ne dit pas combien coûte la liaison entre un routeur et son propre réseau local. Ici, on la compte **0** : le coût vers Lx est le coût du chemin jusqu'à Rx. Si un énoncé donne un coût pour cette liaison, il faut l'ajouter.

### Les zones
Pour un très grand réseau, on le découpe en **zones** (*areas*), reliées à une zone centrale. Chaque routeur ne connaît que la carte de sa zone.

### Avantages et limites
- ✅ Tient compte de la vitesse des liaisons.
- ✅ Réagit vite aux changements.
- ✅ Adapté aux grands réseaux.
- ❌ Demande plus de mémoire et de calcul (la carte complète, Dijkstra).
- ❌ Plus compliqué à configurer.

> **📌 À retenir**
> - OSPF : métrique = coût = $10^8$ / BP (en bits/s). On choisit la plus petite **somme des coûts**.
> - Chaque routeur connaît toute la carte et applique Dijkstra.
> - Une route avec plus de routeurs peut être meilleure si ses liaisons sont rapides.
> - Attention aux unités : Mo/s → × 8 pour avoir des Mb/s.

---
## 8. Le modèle en couches et le client/serveur

Cette partie est surtout un rappel de Première. Il n'y a pas d'exercice dessus dans le cours du prof.

### Le modèle TCP/IP
Pour envoyer des données, on passe par 4 couches. Chaque couche ajoute ses informations, autour de celles de la couche du dessus (c'est l'**encapsulation**) :

| Couche | Rôle | Unité | Exemples |
|---|---|---|---|
| Application | les données du programme | données | HTTP, DNS, SMTP, FTP |
| Transport | découper en morceaux et vérifier qu'ils arrivent | segments | TCP, UDP |
| Réseau | adresser et router | paquets | IP, et les protocoles de routage RIP et OSPF |
| Accès au réseau | faire circuler physiquement les bits | bits | Ethernet, Wi-Fi |

- **TCP** est fiable : il établit une connexion, remet les segments dans l'ordre et redemande ceux qui sont perdus.
- **UDP** est plus rapide mais sans garantie. On l'utilise pour les jeux en ligne, la vidéo en direct ou DHCP.

Le **modèle OSI** détaille la même chose en 7 couches. C'est un modèle théorique.

### Quelques protocoles à connaître
- **DNS** : traduit un nom (`www.exemple.fr`) en adresse IP.
- **DHCP** : donne automatiquement une adresse IP à un appareil.
- **HTTP** : échange de pages web. **HTTPS** est HTTP chiffré avec TLS.
- **ARP** : adresse IP → adresse MAC.
- **ICMP** : messages de contrôle. La commande `ping` l'utilise.

### Le client/serveur
- Le **client** (par exemple le navigateur) envoie une **requête**.
- Le **serveur** attend les requêtes et renvoie une **réponse**.
- Un même ordinateur peut faire tourner plusieurs serveurs : chacun écoute sur un **port** différent (80 pour HTTP, 443 pour HTTPS…).

Le fichier `webserver.py` du prof est un mini serveur web en Python :
1. il écoute sur l'adresse **127.0.0.1** (la boucle locale) et le **port 8080** ;
2. on le lance avec `python webserver.py`, puis on ouvre http://127.0.0.1:8080 dans un navigateur ;
3. le serveur affiche la **requête HTTP** envoyée par le navigateur, qui commence par `GET / HTTP/1.1` ;
4. il répond par `HTTP/1.1 200 OK` (200 veut dire « tout va bien »), suivi de la page HTML ;
5. il ne répond qu'**une seule fois** puis s'arrête, car il est écrit `if True:` et pas `while True:`.

> **📌 À retenir**
> - 4 couches : application, transport (TCP/UDP), réseau (IP), accès au réseau.
> - TCP = fiable, UDP = rapide.
> - DNS : nom → IP. DHCP : donne une IP. ARP : IP → MAC.
> - Client = requête, serveur = réponse. Un serveur écoute sur un port.

import random

mazo = [

    ("1 de espada", 1, 1),
    ("1 de basto", 1, 2),
    ("7 de espada", 7, 3),
    ("7 de oro", 7, 4),

    ("3 de espada", 3, 5),
    ("3 de basto", 3, 5),
    ("3 de oro", 3, 5),
    ("3 de copa", 3, 5),

    ("2 de espada", 2, 6),
    ("2 de basto", 2, 6),
    ("2 de oro", 2, 6),
    ("2 de copa", 2, 6),

    ("1 de oro", 1, 7),
    ("1 de copa", 1, 7),

    ("12 de espada", 0, 8),
    ("12 de basto", 0, 8),
    ("12 de oro", 0, 8),
    ("12 de copa", 0, 8),

    ("11 de espada", 0, 9),
    ("11 de basto", 0, 9),
    ("11 de oro", 0, 9),
    ("11 de copa", 0, 9),

    ("10 de espada", 0, 10),
    ("10 de basto", 0, 10),
    ("10 de oro", 0, 10),
    ("10 de copa", 0, 10),

    ("7 de basto", 7, 11),
    ("7 de copa", 7, 11),

    ("6 de espada", 6, 12),
    ("6 de basto", 6, 12),
    ("6 de oro", 6, 12),
    ("6 de copa", 6, 12),

    ("5 de espada", 5, 13),
    ("5 de basto", 5, 13),
    ("5 de oro", 5, 13),
    ("5 de copa", 5, 13),

    ("4 de espada", 4, 14),
    ("4 de basto", 4, 14),
    ("4 de oro", 4, 14),
    ("4 de copa", 4, 14),
]
mazo_repartir = mazo 

cartas_p1 = []
cartas_p2 = []

for carta_repartir in range(3):
    cartas_p1.append(random.choice(mazo_repartir))
    mazo_repartir.pop(mazo_repartir.index(cartas_p1[carta_repartir]))

print(cartas_p1)
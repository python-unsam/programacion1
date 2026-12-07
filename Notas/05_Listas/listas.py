#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Ejemplos de comprensión de listas (Sección 5.3).
"""

l1 = [x for x in range(10)]

[q for q in l1 if q%2==0]


lista_corta = ['ana',
 'andrea',
 'antonio',
 'antonio',
 'antonio',
 'antonio jose',
 'aurora', 'bruno', 'carla', 'dario', 'elena', 'felipe andres', 'gloria', 'hugo', 'ines', 'julio', 'kevin', 'lucia', 'mario', 'nora', 'oscar', 'pedro', 'quique ramon', 'r. sofia', 'sara', 'tomas', 'ulises', 'vera', 'walter', 'ximena luz', 'yolanda', 'zulema']


a0_nombres = [nom for nom in lista_corta  ]
a1_inicial = [nom[0] for nom in lista_corta  ]
a2_iniciales = [nom[0:3] for nom in lista_corta  ]
a2_solo_si_e = [nom[0:3] for nom in lista_corta if "e" in nom[0:3]  ]
a3_reverso= [nom[::-1] for nom in lista_corta  ]
a32_reverso_de_a2= [nom[::-2] for nom in lista_corta  ]
a4_vocales = [nom for nom in lista_corta if nom[0] in "aeiou"]
a5_vocales = [a for nom in lista_corta for a in nom  if a in "aeiou"]


[ y for y in range(10) ]
[ [y] for y in range(10) ]
[ [x*y for x in range(10)] for y in range(10) ]
[ [sum([x for _ in range(y)]) for x in range(10)] for y in range(10) ]
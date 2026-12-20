K1_immutable_tag_addition : J'etais surpris par le faite que python get default values ones on module initialization (a l'init de function def). not like TS on every function call.
now the function add_tags keep the passed list the same and return a new list with the appended value.
None is immutable, 

K2: utilise set quand l'ordre n'a pas d'importance. Utilise dict.fromkeys() quand tu veux supprimer les doublons tout en conservant l'ordre original.

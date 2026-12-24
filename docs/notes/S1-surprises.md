K1_immutable_tag_addition : J'etais surpris par le faite que python get default values ones on module initialization (a l'init de function def). not like TS on every function call.
now the function add_tags keep the passed list the same and return a new list with the appended value.
None is immutable, 

K2: dict.fromkeys creates a dictionary (key, values), keys are unique and cant be duplicated so a duplicated value dont create a new key yes it updates the new key but without changing its order. from python 3.7 order respecting is garanted in dict.fromkey . set also remove duplicates but it dosnt garante order respecting. since it sort elements based on their Hash not ther order d'input.

K3: 0 , false , None, empty lists, "", 0.0, Decimal("0") et les conteneurs vides are falsy; 0 is falsy in python so we cant use 'or' because 0 will be trated as false and order already paied cant be treated in the function.

k4: I choose list[tuple[str, Decimal]] as type of return because it garantee that all orders will be saved even if two has the same ID, unlike a dictionary, which would overwrite the first value. I didnt create a theard class because it will be overengineering for this simple task maybe later would be betted if we convert it to a proper class.
I use start start=Decimal("0.00") in the sum function because without it an order with 0 Line will returns an int instead of decimal since sum function start by 0 as int

k5: returns a dict will prevent adding unwanted governorate when looking for example for inexisting governorate using name['inexisting']. 

k6: all([]) returns true because it iterate iterations and returns false only if one dosnt meet the condition else it returns true even with empty lists, this cause would be a business logic bug because when we have no orders the function still will returns true silently.
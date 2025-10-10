from pprint import pprint

# funcion para hacer power sets de manera recursiva
def power_set[T](s: list[T]) -> list[list[T]]:
    if not s:
        return [[]]
    # s[::] copia de una lista
    # s[:: -1] copia en reversa de la lista
    temp: list[list[T]] = power_set(s[:-1]) # s[:-1] copia de la lista sin el ultimo elemento
    return temp + [e + [s[-1]] for e in temp]

# Funcion para ordenar el power set por el tamaño y valor de sus sets interiores
def nicely_sorted[T](s: list[list[T]]) -> list[list[T]]:
    
    # funcion que crea una tupla con tamaño y valor de cada set
    def size_and_content(value: list[T]) -> tuple[int, list[T]]:
        return(len(value), value)
    
    return sorted(s, key=size_and_content)

# Flujo principal:
if __name__ == "__main__":
    pprint(power_set([])) # type: ignore
    pprint(power_set(['a']))
    pprint(power_set(['a', 'b']))
    pprint(nicely_sorted(power_set(['a', 'b', 'c'])))
    pprint(nicely_sorted(power_set(['a', 'b', 'c', 'd'])))
d
# Exercício 30: O: aberto e fechado
#
# O O de SOLID diz que o programa deve aceitar coisas novas sem que se mexa no
# que já funciona. Chegou a entrega por drone, e a conta do frete, cheia de
# if, não sabe o que fazer com ela.
#
# 1. Passe a conta de cada entrega para a própria classe, em um método
#    frete(peso).
# 2. O frete do drone é 3 vezes o peso.
# 3. A função calcular agora só pergunta à entrega.
#
# Saída esperada:
#   Correio: 18
#   Moto: 15
#   Drone: 12

class Correio:
    """Cobra 10, mais 2 por quilo."""


class Moto:
    """Cobra sempre 15."""


class Drone:
    """Cobra 3 por quilo."""


def calcular(entrega, peso):
    if isinstance(entrega, Correio):
        return 10 + 2 * peso
    if isinstance(entrega, Moto):
        return 15
    return 0


print("Correio:", calcular(Correio(), 4))
print("Moto:", calcular(Moto(), 4))
print("Drone:", calcular(Drone(), 4))

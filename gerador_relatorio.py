def validar_registros(registros):
    """
    Valida os dados de entrada.
    - A lista não pode estar vazia
    - Nenhum valor pode ser negativo
    """
    if not registros:
        return False

    for item in registros:
        if item < 0:
            return False

    return True


def contar_aprovados(registros, minimo_aprovacao):
    """
    Conta quantos registros atingem o valor mínimo de aprovação.
    """
    contador = 0
    for item in registros:
        if item >= minimo_aprovacao:
            contador += 1
    return contador


def calcular_percentual(total, aprovados):
    """
    Calcula o percentual de aprovação.
    """
    if total == 0:
        return 0
    return (aprovados / total) * 100


def gerar_relatorio(registros, minimo_aprovacao, minimo_aprovados, excelencia):
    """
    Gera um relatório final de avaliação do processo.
    """
    if not validar_registros(registros):
        return "Dados inválidos"

    total = len(registros)
    aprovados = contar_aprovados(registros, minimo_aprovacao)
    percentual = calcular_percentual(total, aprovados)

    if aprovados >= excelencia:
        status = "Excelente"
    elif aprovados >= minimo_aprovados:
        status = "Aprovado"
    else:
        status = "Reprovado"

    relatorio = (
        f"Total de registros: {total}\n"
        f"Aprovados: {aprovados}\n"
        f"Percentual de aprovação: {percentual:.0f}%\n"
        f"Status final: {status}"
    )

    return relatorio

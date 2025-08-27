# calculadora/parser.py

import re

from . import taylor_series

# Dicionário de constantes matemáticas permitidas
CONSTANTS = {
    'pi': 3.141592653589793,
    'e': 2.718281828459045,
}

# Dicionário mapeando nomes de função para as implementações de Taylor
TAYLOR_FUNCTIONS = {
    'sin': taylor_series.sine,
    'cos': taylor_series.cosine,
    'ln': taylor_series.natural_log,
    'exp': taylor_series.exponential,
}

def _safe_eval_arithmetic(sub_expr: str):
    """
    Avalia uma sub-expressão aritmética de forma segura.
    """
    for name, value in CONSTANTS.items():
        sub_expr = sub_expr.replace(name, str(value))

    allowed_chars = "0123456789.+-*/() e"
    if any(char not in allowed_chars for char in sub_expr):
        raise ValueError(f"Expressão aritmética contém caracteres inválidos: {sub_expr}")
    
    return eval(sub_expr)


def evaluate_expression(expr: str):
    """
    Função principal do parser, agora com conversão de graus para radianos.
    """
    expr = expr.strip().lower()

    pattern = re.compile(r'([a-z]+)\(([^()]*)\)')

    while (match := pattern.search(expr)):
        func_name = match.group(1)
        argument_str = match.group(2)
        full_match = match.group(0)

        if func_name not in TAYLOR_FUNCTIONS:
            raise ValueError(f"Função '{func_name}' desconhecida.")

        # 1. Resolve o argumento para obter um valor numérico
        argument_val = _safe_eval_arithmetic(argument_str)

        # --- MODIFICADO: Bloco de conversão Graus -> Radianos ---
        # Se a função for seno ou cosseno, converte o argumento para radianos
        if func_name in ['sin', 'cos']:
            # Usamos a fórmula: radianos = graus * (pi / 180)
            pi = CONSTANTS['pi']
            value_to_calculate = argument_val * (pi / 180)
        else:
            # Para outras funções (ln, exp), usa o valor diretamente
            value_to_calculate = argument_val

        # 2. Pega a função de Taylor correspondente
        taylor_func = TAYLOR_FUNCTIONS[func_name]

        # 3. Aplica a função de Taylor ao valor (agora em radianos, se aplicável)
        result = taylor_func(value_to_calculate)

        # 4. Substitui a chamada da função pelo seu resultado numérico
        expr = expr.replace(full_match, str(result))

    return _safe_eval_arithmetic(expr)
# calculadora/taylor_series.py

# Definimos o número de termos para a aproximação da série.
# Quanto maior o número, maior a precisão, mas maior o custo computacional.
NUM_TERMS = 80

def factorial(n):
    """Calcula o fatorial de um número n."""
    if n == 0:
        return 1
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result

def exponential(x):
    """Calcula e^x usando a Série de Taylor."""
    result = 0.0
    for n in range(NUM_TERMS):
        term = (x ** n) / factorial(n)
        result += term
    return result

def sine(x):
    """Calcula sin(x) usando a Série de Taylor. x deve estar em radianos."""
    result = 0.0
    for n in range(NUM_TERMS):
        # Coeficiente (-1)^n
        sign = (-1) ** n
        # Expoente e fatorial (2n + 1)
        exponent = 2 * n + 1
        term = (x ** exponent) / factorial(exponent)
        result += sign * term
    return result

def cosine(x):
    """Calcula cos(x) usando a Série de Taylor. x deve estar em radianos."""
    result = 0.0
    for n in range(NUM_TERMS):
        # Coeficiente (-1)^n
        sign = (-1) ** n
        # Expoente e fatorial (2n)
        exponent = 2 * n
        term = (x ** exponent) / factorial(exponent)
        result += sign * term
    return result

def natural_log(y):
    """Calcula ln(y) para y > 0 usando uma série otimizada."""
    if y <= 0:
        raise ValueError("Logaritmo natural é definido apenas para números positivos.")
    
    # Usamos a fórmula baseada na tangente hiperbólica inversa para convergência rápida
    x = (y - 1) / (y + 1)
    
    result = 0.0
    for n in range(NUM_TERMS):
        exponent = 2 * n + 1
        term = (x ** exponent) / exponent
        result += term
        
    return 2 * result
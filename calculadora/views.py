# calculadora/views.py

from django.shortcuts import render
from django.http import JsonResponse
import json
from . import parser # Importamos o nosso novo parser

def calculator_view(request):
    if request.method == 'GET':
        return render(request, 'calculadora/index.html')

    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            expression = data.get('expression', '')
            
            if not expression:
                return JsonResponse({'error': 'Expressão vazia'}, status=400)

            # A mágica acontece aqui: passamos a string inteira para o parser
            result = parser.evaluate_expression(expression)
            
            return JsonResponse({'result': result})

        except (ValueError, TypeError, SyntaxError) as e:
            return JsonResponse({'error': f'{e}'}, status=400)
        except Exception as e:
            # Captura outros erros inesperados
            return JsonResponse({'error': 'Erro interno no servidor'}, status=500)

    return JsonResponse({'error': 'Método não permitido'}, status=405)
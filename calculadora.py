import flet as ft

def main(page: ft.Page):

    page.title = 'Calculadora'
    num1 = ft.TextField(label='Primeiro número')
    num2 = ft.TextField(label='Segundo número')
    resultado = ft.Text('Resultado:')
    def calcular(e):
        n1 = float(num1.value)
        n2 = float(num2.value)
        r = n1 + n2
        resultado.value = f'Resultado: {r}'
        page.update()
    page.add(num1, num2, resultado)

ft.app(target=main)

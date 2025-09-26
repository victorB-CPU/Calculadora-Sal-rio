from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def calcular_salario():
    resultado = None
    erro = None

    if request.method == 'POST':
        try:
            # Captura os dados do formulário
            salario_bruto = float(request.form['salario'])
            dependentes = int(request.form['dependentes'])

            # Validações
            if salario_bruto < 0:
                erro = "Salário não pode ser negativo."
            elif dependentes < 0:
                erro = "Número de dependentes não pode ser negativo."
            else:
                # Cálculo do INSS
                inss = salario_bruto * 0.08

                # Cálculo do IR
                ir = 0
                if salario_bruto > 2500:
                    ir = salario_bruto * 0.15

                # Desconto por dependentes
                desconto_dependentes = dependentes * 200

                # Salário líquido
                salario_liquido = salario_bruto - inss - ir + desconto_dependentes
                resultado = round(salario_liquido, 2)
        except ValueError:
            erro = "Entradas inválidas. Informe números válidos."

    return render_template('index.html', resultado=resultado, erro=erro)

if __name__ == '__main__':
    app.run(debug=True)
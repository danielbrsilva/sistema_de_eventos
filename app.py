from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Dados fictícios para simular um banco de dados
eventos_db = [
    {"id": 1, "nome": "Workshop de Python", "data": "22/05/2026", "desc": "Aprenda Flask do zero."},
    {"id": 2, "nome": "Congresso de Tech", "data": "22/10/2026", "desc": "As tendências para o futuro."},
]

@app.route('/')
def index():
    return render_template('index.html', eventos=eventos_db)

@app.route('/eventos')
def eventos():
    return render_template('eventos.html', eventos=eventos_db)

@app.route('/evento/<int:id>')
def evento_detalhe(id):
    # Busca o evento pelo ID
    evento = next((e for e in eventos_db if e['id'] == id), None)
    return render_template('detalhes.html', evento=evento)

@app.route('/inscricao', methods=['GET', 'POST'])
def inscricao():
    if request.method == 'POST':
        # Aqui você processaria os dados do formulário
        return "Inscrição realizada com sucesso!"
    return render_template('inscricao.html')

if __name__ == '__main__':
    app.run(debug=True)
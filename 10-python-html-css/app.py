from flask import Flask, render_template

# CRIAR UMA VARIAVEL (app) COM AS FUNCIONALIDADES DO FLASK
app = Flask(__name__)

#FUNÇÃO PARA CHAMAR O ARQUIVO PRINCIPAL(index.html)
@app.route('/')
def home():
    return render_template('index.html')

@app.route('Sobre')
def home():
    return render_template('index.html')

#FUNÇÃO PARA EXECUTAR O ARQUIVO PYTHON(app.py)
if __name__ == '__main__':
    app.run(debug=True)


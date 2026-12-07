from flask import Flask, request, redirect, render_template_string
import requests

app = Flask(__name__)
tasks = []
PAGE = '''<!doctype html><html lang="pt-BR"><meta charset="utf-8"><title>AppSec Lab</title>
<h1>Laboratório de tarefas</h1><form method="post"><input name="task" required maxlength="200"><button>Adicionar</button></form>
<ul>{% for task in tasks %}<li>{{ task }}</li>{% endfor %}</ul></html>'''

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        task = request.form.get('task', '').strip()
        if task and len(task) <= 200:
            tasks.append(task)
        return redirect('/')
    return render_template_string(PAGE, tasks=tasks)

@app.get('/status')
def status():
    # Prepara uma requisição sem enviá-la à rede.
    prepared = requests.Request('GET', 'http://127.0.0.1:5000/').prepare()
    return {'status': 'ok', 'method': prepared.method}

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000, debug=False)

from flask import Flask, request, redirect, render_template_string
import requests


app = Flask(__name__)

tasks = []


PAGE = '''
<!doctype html>
<html lang="pt-BR">
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>AppSec Lab Xmart</title>

    <style>
        * {
            box-sizing: border-box;
            margin: 0;
            padding: 0;
        }

        body {
            font-family: "Segoe UI", Arial, sans-serif;
            min-height: 100vh;

            background:
                radial-gradient(
                    circle at top left,
                    #ffe6f0 0,
                    transparent 35%
                ),
                radial-gradient(
                    circle at bottom right,
                    #e8e2ff 0,
                    transparent 30%
                ),
                #f8f7fb;

            color: #4f4653;
        }

        .page {
            width: min(920px, 92%);
            margin: 48px auto;
        }

        .hero {
            margin-bottom: 28px;
        }

        .badge {
            display: inline-flex;
            align-items: center;
            gap: 8px;

            background: #ffffff;

            border: 1px solid #eadfea;

            padding: 8px 13px;

            border-radius: 999px;

            color: #a05d86;

            font-size: 13px;
            font-weight: 600;

            box-shadow:
                0 6px 20px
                rgba(91, 70, 90, 0.06);
        }

        .hero h1 {
            margin-top: 16px;

            font-size: 38px;

            line-height: 1.1;

            color: #5a4658;
        }

        .hero p {
            margin-top: 10px;

            color: #8a7c89;

            font-size: 15px;
        }

        .panel {
            background:
                rgba(255, 255, 255, 0.94);

            border: 1px solid #ece5ec;

            border-radius: 24px;

            padding: 28px;

            box-shadow:
                0 16px 45px
                rgba(94, 72, 94, 0.08);
        }

        .section-title {
            font-size: 18px;

            color: #6a5264;

            margin-bottom: 14px;
        }

        form {
            display: flex;

            gap: 12px;
        }

        input {
            flex: 1;

            padding: 14px 16px;

            border:
                1px solid #e5dce5;

            border-radius: 14px;

            background: #fcfbfd;

            color: #4f4653;

            font-size: 15px;

            outline: none;

            transition: 0.2s ease;
        }

        input:focus {
            border-color: #c58db0;

            box-shadow:
                0 0 0 4px
                rgba(197, 141, 176, 0.12);

            background: #ffffff;
        }

        input::placeholder {
            color: #afa4ae;
        }

        button {
            padding: 14px 20px;

            border: none;

            border-radius: 14px;

            background:
                linear-gradient(
                    135deg,
                    #b979a2,
                    #9f84c9
                );

            color: white;

            font-weight: 700;

            cursor: pointer;

            box-shadow:
                0 8px 18px
                rgba(159, 132, 201, 0.18);

            transition: 0.2s ease;
        }

        button:hover {
            transform:
                translateY(-1px);

            box-shadow:
                0 10px 22px
                rgba(159, 132, 201, 0.24);
        }

        .divider {
            height: 1px;

            background: #eee8ee;

            margin: 28px 0;
        }

        .tasks-header {
            display: flex;

            align-items: center;

            justify-content:
                space-between;

            gap: 16px;

            margin-bottom: 16px;
        }

        .tasks-header h2 {
            font-size: 18px;

            color: #6a5264;
        }

        .count {
            background: #f5eff7;

            color: #8d6a87;

            border:
                1px solid #eadfea;

            padding: 7px 11px;

            border-radius: 999px;

            font-size: 12px;

            font-weight: 600;
        }

        ul {
            list-style: none;

            display: grid;

            gap: 10px;
        }

        li {
            display: flex;

            align-items: center;

            gap: 12px;

            background: #fcfbfd;

            border:
                1px solid #ece5ec;

            border-radius: 16px;

            padding: 14px 16px;

            transition: 0.2s ease;
        }

        li:hover {
            background: #ffffff;

            transform:
                translateY(-1px);

            box-shadow:
                0 7px 18px
                rgba(94, 72, 94, 0.06);
        }

        .task-dot {
            width: 10px;

            height: 10px;

            min-width: 10px;

            border-radius: 999px;

            background:
                linear-gradient(
                    135deg,
                    #d58daf,
                    #a990d3
                );

            box-shadow:
                0 0 0 4px
                #f5edf3;
        }

        .empty {
            text-align: center;

            border:
                1px dashed #dccfdc;

            border-radius: 18px;

            background: #fbf8fc;

            padding: 30px 20px;
        }

        .empty-icon {
            font-size: 30px;

            margin-bottom: 8px;
        }

        .empty strong {
            display: block;

            color: #725d70;

            margin-bottom: 5px;
        }

        .empty span {
            color: #9c8f9b;

            font-size: 13px;
        }

        footer {
            margin-top: 18px;

            display: flex;

            justify-content:
                space-between;

            gap: 10px;

            color: #a295a1;

            font-size: 12px;

            padding: 0 4px;
        }

        .status {
            display: inline-flex;

            align-items: center;

            gap: 6px;
        }

        .status-dot {
            width: 7px;

            height: 7px;

            background: #73bf93;

            border-radius: 50%;
        }

        @media (max-width: 650px) {

            .page {
                margin: 28px auto;
            }

            .hero h1 {
                font-size: 31px;
            }

            .panel {
                padding: 20px;
            }

            form {
                flex-direction: column;
            }

            button {
                width: 100%;
            }

            footer {
                flex-direction: column;

                align-items: center;
            }
        }
    </style>
</head>

<body>

    <main class="page">

        <section class="hero">

            <div class="badge">
                ✦ AppSec Lab Xmart
            </div>

            <h1>
                Ambiente de estudos para XGuardian, análises e tarefas de AppSec.
            
            </h1>

            <p>
                Ambiente de estudos XGuardian, análises e tarefas
                do seu ambiente de AppSec.
            </p>

        </section>


        <section class="panel">

            <h2 class="section-title">
                Nova tarefa
            </h2>


            <form method="post">

                <input
                    name="task"
                    placeholder="Ex.: analisar dependências vulneráveis"
                    maxlength="200"
                    required
                    autocomplete="off"
                >

                <button type="submit">
                    Adicionar
                </button>

            </form>


            <div class="divider"></div>


            <div class="tasks-header">

                <h2>
                    Minhas tarefas
                </h2>

                <span class="count">
                    {{ tasks|length }} cadastrada(s)
                </span>

            </div>


            {% if tasks %}

                <ul>

                    {% for task in tasks %}

                        <li>

                            <span class="task-dot"></span>

                            <span>
                                {{ task }}
                            </span>

                        </li>

                    {% endfor %}

                </ul>

            {% else %}

                <div class="empty">

                    <div class="empty-icon">
                        ♡
                    </div>

                    <strong>
                        Seu laboratório está organizado
                    </strong>

                    <span>
                        Adicione uma tarefa para começar
                        seus estudos.
                    </span>

                </div>

            {% endif %}

        </section>


        <footer>

            <span>
                AppSec Lab • ambiente educacional
            </span>

            <span class="status">

                <span class="status-dot"></span>

                Servidor local ativo

            </span>

        </footer>

    </main>

</body>
</html>
'''


@app.route('/', methods=['GET', 'POST'])
def index():

    if request.method == 'POST':

        task = request.form.get(
            'task',
            ''
        ).strip()

        if task and len(task) <= 200:
            tasks.append(task)

        return redirect('/')

    return render_template_string(
        PAGE,
        tasks=tasks
    )


@app.get('/status')
def status():

    prepared = requests.Request(
        'GET',
        'http://127.0.0.1:5000/'
    ).prepare()

    return {
        'status': 'ok',
        'method': prepared.method
    }


if __name__ == '__main__':

    app.run(
        host='127.0.0.1',
        port=5000,
        debug=False
    )
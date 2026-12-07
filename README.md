# AppSec Lab — versão inicial

Laboratório educacional de gerenciamento de tarefas em memória. Flask renderiza a interface usando Jinja2; Werkzeug fornece a infraestrutura HTTP; Requests prepara uma requisição local sem enviá-la. Não há banco de dados nem dados reais. **Não publicar ou implantar em produção.** Debug desativado.

## Execução isolada (recomendada)
Requer Docker e internet apenas para construir a imagem e baixar pacotes. Na raiz:

```sh
docker build -t appsec-lab:baseline .
docker run --rm --network none appsec-lab:baseline python -m unittest -v
```

Os testes exercitam a aplicação sem rede. Para explorar a interface visual, use uma VM isolada, sem acesso à internet após instalar dependências:

```sh
python -m venv .venv
```

Windows PowerShell: `.\.venv\Scripts\Activate.ps1`.
macOS/Linux: `source .venv/bin/activate`.

```sh
python -m pip install -r requirements.txt
python -m pip check
python -m unittest -v
python app.py
```

Abra http://127.0.0.1:5000 dentro da VM. Pare com Ctrl+C. Não altere o bind para 0.0.0.0. As tarefas desaparecem ao encerrar.

## Inventário e análise
`requirements.in` lista dependências diretas; `requirements.txt` fixa versões diretas e transitivas previstas. Confira o ambiente efetivo com `python -m pip freeze` e `python -m pip inspect`.

Para SCA, em ambiente separado com acesso autorizado ao serviço de auditoria:

```sh
python -m pip install pip-audit
python -m pip_audit -r requirements.txt
```

O auditor consulta bases externas; não precisa iniciar a aplicação. Um código de saída não zero pode indicar achados. Compare com `docs/vulnerabilidades.md`. Não envie código ou dados corporativos a serviços externos sem autorização. Use o manifesto no Sonatype/XGuardian conforme orientações internas.

## Git
A versão inicial está preservada na tag `baseline-v1`. Confira com `git log --oneline` e `git tag`. Para futuras correções, crie `git switch -c remediation` sem alterar a tag inicial. O repositório é local; publique somente em repositório privado autorizado.

## Documentação
- `docs/vulnerabilidades.md`: causas, riscos e correções.
- `docs/registro.md`: andamento, limitações e dúvidas.

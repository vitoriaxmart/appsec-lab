# Registro de atividade

## Dashboard — 08/12/2026

O laboratório passou a ter páginas de dashboard, segurança e diagnóstico. A interface de segurança consome um relatório JSON local do pip-audit. A presença do relatório não identifica automaticamente o commit auditado, o ambiente ou a data da análise. A página de diagnóstico compartilha os dados de `/status` e oferece um link para consultar o endpoint. As integrações com Sonatype e XGuardian continuam previstas.

## Preparação inicial — 07/12/2026

Realizado: criação de aplicação simples, manifesto de dependências, testes funcionais, instruções de isolamento, pesquisa de três CVEs em avisos públicos e preparação do versionamento Git.

Dúvidas para investigar: como o SCA distingue dependências diretas e transitivas? Como a ferramenta determina alcance e prioridade? Como registrar evidências de uma correção sem perder o baseline?

Pendências: executar build e instalação no ambiente autorizado; confirmar árvore instalada; executar pip-audit e ferramentas corporativas; salvar evidências; registrar resultados reais no chamado. Não foi realizado teste de exploração. Não foi criado repositório remoto nem atualizado GLPI.

Validação na preparação: compilação sintática de app.py e test_app.py concluída. Testes funcionais bloqueados por ausência de Flask no ambiente de criação (ModuleNotFoundError). Build Docker e auditoria ainda não executados.

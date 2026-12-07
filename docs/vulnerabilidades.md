# Inventário de vulnerabilidades selecionadas

| Componente | Versão | CVE | Mínimo corrigido para a CVE | Tipo |
|---|---|---|---|---|
| Requests | 2.30.0 | CVE-2023-32681 | 2.31.0 | Direta |
| Jinja2 | 3.1.3 | CVE-2024-34064 | 3.1.4 | Transitiva |
| Werkzeug | 3.0.2 | CVE-2024-34069 | 3.0.3 | Transitiva |

## Requests
Credenciais de proxy podem vazar em determinados redirecionamentos. Risco de exposição de credenciais. Atualizar e testar redirecionamentos. O laboratório não usa proxy nem envia requisições; a condição de exploração não foi demonstrada.
Fonte: https://github.com/advisories/GHSA-j8r2-6x86-q33q

## Jinja2
Validação insuficiente das chaves do filtro xmlattr pode permitir injeção de atributos HTML, com possível XSS. Atualizar e não permitir chaves arbitrárias. O laboratório não usa xmlattr.
Fonte: https://github.com/advisories/GHSA-h75v-3vvj-5mfj

## Werkzeug
O depurador pode permitir execução de código sob determinadas condições de interação com domínio controlado por atacante. Atualizar e manter debug desativado. O laboratório roda sem depurador.
Fonte: https://github.com/advisories/GHSA-2g68-c3qc-8985

## Conceitos
Diretas: Flask e Requests. Transitivas: Jinja2, Werkzeug e outros requisitos das bibliotecas diretas, fixados no manifesto por reprodutibilidade. SCA identifica riscos em componentes; SAST examina o código próprio, por exemplo construção insegura de consultas SQL. Nenhuma exploração é necessária para comprovar a presença de uma versão afetada. Presença, alcance e explorabilidade são conclusões distintas.

As versões mínimas corrigem somente as CVEs citadas. Antes de uso real, escolher versões suportadas, auditar novamente e testar compatibilidade. Outras CVEs podem existir. Este inventário documental não equivale a um relatório de scanner.

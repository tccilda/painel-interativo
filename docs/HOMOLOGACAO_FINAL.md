# Homologação final do Monitor de Previsão

## Estado da entrega

| Dimensão | Estado verificado |
| --- | --- |
| Software | O PR #9 integrou a `dev` à `main` em `a43a4f069a0e6751df96ae2ce5a3f72e9e24cca3`, com merge convencional. A árvore aprovada permaneceu idêntica no merge, e a `dev` foi sincronizada por fast-forward. A CI do merge aprovou 542 testes em Windows e 542 em Ubuntu. [PR #9](https://github.com/tccilda/painel-interativo/pull/9) · [CI do merge](https://github.com/tccilda/painel-interativo/actions/runs/47052092578) |
| Publicação | Em 03/12/2026, a implantação a partir da `main` com Python 3.13.18 abriu as três abas sem login antes da transferência do domínio. O app legado permanece disponível em endereço de contingência. A amostra V5 continua como fonte oficial, com o acervo integral HTTPS desabilitado. [App oficial](https://monitor-de-previsao-tcc.streamlit.app/) · [App paralelo](https://monitor-de-previsao-homologacao.streamlit.app/) · [Legado](https://monitor-de-previsao-legado.streamlit.app/) |
| Metodologia | Proveniência regional e resultados exportados verificados no recorte indicado. Delimitação na monografia, hipótese oficial, posição e latência da carga e reprodução do treinamento dependem de evidência ou decisão do grupo. |

A revisão corretiva partiu da `main` em `26bd008`, da `dev` em `a7ff423` e da ponta do redesign em `a4278ee`. O grupo confirmou a promoção e a publicação amostral em 03/12/2026. A tag identifica o commit estável publicado. [Releases do projeto](https://github.com/tccilda/painel-interativo/releases)

## Histórico

| Entrega | Evidência |
| --- | --- |
| Consolidação da versão estável | [PR #1](https://github.com/tccilda/painel-interativo/pull/1), merge `26bd008` |
| Amostra pública ampliada | [PR #2](https://github.com/tccilda/painel-interativo/pull/2), merge `8f9ab78` |
| Acabamento da interface | [PR #3](https://github.com/tccilda/painel-interativo/pull/3), merge `fcb7b09` |
| Resultados científicos | [PR #4](https://github.com/tccilda/painel-interativo/pull/4), merge `c0376f7` |
| Fundamentação e preparação da versão final | [PR #5](https://github.com/tccilda/painel-interativo/pull/5), merge `0786b98` |
| Experimento complementar e narrativa científica | Commit `a7ff423` da `dev` |
| Redesign | [PR #6](https://github.com/tccilda/painel-interativo/pull/6), fechado automaticamente como integrado. Seus commits foram preservados pelo merge de preparação `c2a5095` e pelo merge do PR #7. |
| Integração de pré-release | [PR #7](https://github.com/tccilda/painel-interativo/pull/7), merge `b49e493` em `dev`, árvore `7e0a285286bd5543e9b8f7e74d84eef0dbc1545f`. |
| Correções da homologação | [PR #8](https://github.com/tccilda/painel-interativo/pull/8), merge `710b83e` em `dev`, com cinco CSVs de calendário e intervalos de data legíveis em largura móvel. |
| Promoção da versão estável | [PR #9](https://github.com/tccilda/painel-interativo/pull/9), merge `a43a4f0` em `main` e fast-forward da `dev`. |

## Verificação local de 27/11/2026

- **514 testes aprovados** na execução integral em Windows, Python 3.13.14, com avisos de sintaxe e depreciação tratados como erros. A suíte cobre interface, filtros, referências, Ano-Novo, exportações, datas civis e os cartões de redução, inclusive valores negativos e N/D.
- Inicialização HTTP 200 nas três rotas. Dependências e seleção do pacote público aprovadas. A amostra V5 preserva **1.420 emissões reais**, 51.120 passos, 22 meses e 88 partições. Os dados, manifestos e contratos científicos ficaram idênticos aos da `dev`.
- A auditoria reproduziu **72 MAEs em 24 recortes** lendo as 88 partições do acervo V5 local. A contagem de pares e de pares MAPE de cada recorte coincide com os agregados publicados.
- O navegador percorreu as três abas em 1366 × 768, 1920 × 1080 e 2560 × 1440 sem rolagem horizontal da página. Na retrospectiva de 2026, alternou 24 h e 48 h, o mês, a data e a hora. O CSV exportado para a origem local de 22/10/2026 às 06:00, hipótese UTC, conservou 48 linhas com passos 1–48, unidade MWmed e identificador `ONS_SECO_piloto`.
- Em Desempenho, o teste de 2025 sob a hipótese São Paulo, 24 h, apresentou reduções de 46,58% e 80,38% nos cartões. A tabela de sensibilidade abriu e o caso de Ano-Novo de 48 h sob UTC exibiu 48 alvos comuns e o maior erro de 7.838,44 MWmed. Em Sazonalidade, o calendário exibiu 24.837 de 24.840 horas esperadas, datas civis e os registros raros.
- Medição indicativa em uma sessão local aquecida. Tempo do clique até o primeiro gráfico visível entre **0,23 e 0,66 s** nas nove navegações observadas. Após o roteiro, o processo Streamlit apresentou **190,0 MiB residentes**, com pico residente de **242,5 MiB** e **646,1 MiB de memória privada**. As medições não incluem rede, execução a frio, concorrência ou limites da nuvem.

## Verificação pós-merge em 02/12/2026

No SHA `b49e49369caa7f9e2961d06727844cb7d1265bc2`, a suíte completa aprovou **530 testes em 144,03 s**. A suíte diagnóstica separada aprovou **15 testes em 15,50 s**. `pip check`, auditoria dos 218 arquivos do índice público e smoke HTTP das três rotas passaram. O GitHub Actions aprovou os jobs de Windows e Ubuntu para o SHA integrado. [Execução do CI](https://github.com/tccilda/painel-interativo/actions/runs/46838354270)

## Histórico da homologação paralela no Community Cloud — 02/12/2026

A documentação oficial trata organização, repositório, branch e entrada como coordenadas da implantação. A migração será por um app separado. Preserve o endereço em uso até o aceite da substituta. [Procedimento oficial para mudança de origem](https://docs.streamlit.io/deploy/streamlit-community-cloud/manage-your-app/rename-your-app)

Em 02/12/2026, a sessão administrativa do workspace `tccilda` confirmou que o app paralelo existente usa `tccilda/painel-interativo/dev/streamlit_app.py` e tem a opção pública selecionada. Os logs após a reativação registraram clonagem, busca de código e Python 3.13.18. As 172 linhas visíveis não identificaram o SHA do checkout. O campo Secrets estava vazio. A amostra V5 seguiu como fonte usada na sessão visitante. [App paralelo](https://monitor-de-previsao-homologacao.streamlit.app/)

1. Confirme que `dev` aponta a `b49e49369caa7f9e2961d06727844cb7d1265bc2` e mantenha a referência congelada durante a homologação. A CI de Windows e Ubuntu passou nesse SHA. [Execução do CI](https://github.com/tccilda/painel-interativo/actions/runs/46838354270)
2. Use o app paralelo já configurado no workspace `tccilda` com `tccilda/painel-interativo`, branch `dev`, entrada `streamlit_app.py` e Python 3.13. O roteiro de criação serve para reprodução se for necessário outro ambiente. [Guia de implantação](DEPLOY_STREAMLIT.md#homologação-em-aplicativo-paralelo)
3. Confira coordenadas, build e SHA associado ao candidato, registre URL e horário, e faça o [roteiro de homologação](DEPLOY_STREAMLIT.md#homologação-em-aplicativo-paralelo) em sessão sem login e em diferentes resoluções. Registre tempo até renderizar em sessão fria e aquecida e consumo de memória quando a plataforma expuser telemetria. Anote qualquer limitação de medição.
4. Com revisão do grupo, CI e homologação aprovadas, abra PR de `dev` para `main` com merge convencional. Verifique o SHA pós-merge, sincronize `dev` por fast-forward e repita os testes. Registre a tag só após decisão do grupo. Faça um novo deploy a partir da `main` oficial e repita as verificações públicas. A troca de endereço aguarda confirmação do novo app.

| Evidência na nuvem | Registro |
| --- | --- |
| SHA candidato | `dev` em `b49e49369caa7f9e2961d06727844cb7d1265bc2`, após o [PR #7](https://github.com/tccilda/painel-interativo/pull/7) |
| URL paralela, Python efetivo e logs | [App paralelo](https://monitor-de-previsao-homologacao.streamlit.app/) com configuração pública, Python 3.13.18 e registro de checkout pós-merge. SHA efetivamente servido a confirmar. |
| Roteiro em sessão sem login | Em 02/12/2026, 20h56–21h00 em São Paulo. Três abas em desktop e viewport de 390 × 844. V5 24 h e 48 h, hipóteses UTC e São Paulo, retrospectiva de 2026, indicadores, referências, XGBoost e alternativa, N/D, Ano-Novo, clima e calendário renderizaram. |
| Exportações | Cinco CSVs conferidos. O CSV V5 de 48 h foi idêntico ao ensaio local do candidato. O controle de CSV do calendário estava habilitado e o arquivo não foi capturado no roteiro público. |
| Ocorrências | Nenhuma exceção visível nos fluxos registrados. Um aviso administrativo da API de estado do widget de intervalo climático foi registrado sem impedir a renderização. |
| Distribuição | Aceite do grupo registrado para a amostra versionada. Autorizações específicas para acervo integral V5, ZIP legado e metadados de proveniência seguem pendentes de comprovação. A fonte integral HTTPS segue desabilitada. |
| Roteiro sem login, latência e memória do app paralelo | Pendente de verificação em sessão independente. |
| SHA final, tag, URL definitiva e aceite | Pendente de promoção e nova homologação |

## Correções para a próxima homologação

- O servidor registra o SHA local completo e o estado dos arquivos rastreados na primeira execução por processo. A prova em produção depende de observar essa linha no checkout implantado. [Procedimento](DEPLOY_STREAMLIT.md#revisão-no-log-do-servidor)
- A aba Sazonalidade oferece CSVs explícitos para cobertura, contagens horárias, registros raros, inventário e pendências. Os arquivos usam UTF-8 com BOM e valores anteriores à formatação visual. Cobertura, contagens e registros raros passam pelos filtros do perfil. O inventário acompanha a hipótese de horário. As pendências acompanham o pacote versionado.
- Em telas de até 430 px, os intervalos de análise e de clima passam a ocupar uma linha inteira. O roteiro local verificou sete resoluções, de 360 × 800 a 2560 × 1440.

## Funcionalidades e limites

As três abas cobrem previsões V5 de 24 h e 48 h, recortes das versões V1–V5, comparação com referências, sensibilidade ao carimbo, estudo de Ano-Novo, sazonalidade, clima, calendário e exportação. A amostra pública é seletiva. A consulta integral na nuvem é complementar e depende de autorização para distribuição. Alguns controles nativos do Streamlit seguem a configuração do navegador.

A carga é regional e os dados de clima e calendário no Rio têm alcance local. A verificação de saídas descreve erro retrospectivo e fornece evidência para o painel. A capacidade operacional, o uso de atributos na emissão e a ausência de vazamento no treinamento exigem auditoria própria. [Metodologia](METODOLOGIA_CIENTIFICA.md) · [Pendências do grupo](PENDENCIAS_GRUPO.md)

## Contingência para a banca

Em um checkout do SHA revisado, instale previamente as dependências, preserve a amostra versionada e rode o aplicativo localmente. Para apresentação sem internet, teste a mesma máquina com a rede desconectada antes da banca. Os cartões, métricas e partições da amostra já acompanham o projeto. Guarde em separado os CSVs de demonstração e o [roteiro de perguntas](QUESTOES_BANCA.md).

```powershell
python -m pip install -r requirements.txt
python -m streamlit run streamlit_app.py --server.address 127.0.0.1 --server.port 8501
```

Abra [o painel local](http://127.0.0.1:8501/) e apresente a retrospectiva, os cartões, o estudo de caso e o calendário. Confira previamente se as variáveis `ENERGY_FORECAST_DETAIL_*` e `ENERGY_FORECAST_ALLOW_DEMO` estão ausentes no ambiente da apresentação amostral.

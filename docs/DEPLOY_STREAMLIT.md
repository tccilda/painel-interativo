# Publicação do Monitor de Previsão no Streamlit Community Cloud

O catálogo regional **ONS Sudeste/Centro-Oeste** é a fonte padrão. Em um checkout limpo, as três abas usam os dados compactos versionados, com métricas, série auditada, calendário e uma amostra real da V5. A cobertura aparece no Explorador. O commit estável e o roteiro de migração estão no [registro de consolidação](CONSOLIDACAO_2026-11-26.md).

## Configuração da demonstração acadêmica

| Campo | Valor |
| --- | --- |
| Repositório GitHub | `tccilda/painel-interativo` |
| Branch estável para publicação | `main` |
| Arquivo principal | `streamlit_app.py` |
| Python | 3.13 em **Advanced settings** |
| Dependências | `requirements.txt` |
| Demonstração sintética | `ENERGY_FORECAST_ALLOW_DEMO` ausente ou falsa |
| Configuração de dados externos | Dispensável para a amostra. Necessária para o acervo completo |

A pessoa responsável pelo app deve confirmar permissão para implantar a branch na organização, visibilidade e endereço efetivos. Para um app já existente, confirme a branch associada e o commit em execução. Registre a URL efetiva após verificar o acesso do público autorizado. O subdomínio histórico `energy-forecast-tcc` era uma sugestão do plano inicial. [Instruções oficiais de implantação](https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/deploy)

## Homologação em aplicativo paralelo

| Campo | Candidato integrado | Depois da promoção aprovada |
| --- | --- | --- |
| Repositório | `tccilda/painel-interativo` | Mesmo repositório |
| Branch | `dev`, candidato `b49e49369caa7f9e2961d06727844cb7d1265bc2`. SHA servido a confirmar. | `main`, após a promoção |
| Entrada e ambiente | `streamlit_app.py`, Python 3.13.18 verificado nos logs | Mesma entrada e Python 3.13 |
| Dados | Amostra V5 versionada com 1.420 emissões, 51.120 passos, 22 meses e 88 partições | Amostra V5, com acervo integral opcional |
| Endereço | [Subdomínio de homologação](https://monitor-de-previsao-homologacao.streamlit.app/) | Validar disponibilidade do endereço definitivo na janela de troca |

1. Confirme o SHA de `dev` antes de implantar. Registre os resultados dos jobs Windows e Ubuntu no SHA integrado, o responsável pela homologação e a janela de teste. Use o checkout limpo abaixo para conferir pacote e rotas. Na consulta de 01/12/2026, o ambiente de teste anterior usava `feat/redesign-interface`. [PR de integração](https://github.com/tccilda/painel-interativo/pull/7) · [Prévia visual anterior](https://monitor-de-previsao-teste.streamlit.app/)
2. Use o app paralelo existente no workspace `tccilda`. Para reproduzir o ambiente em outro app, confirme acesso administrativo e autorização do GitHub, use as coordenadas acima com um subdomínio separado e deixe os ajustes de dados externos e de demonstração ausentes. A amostra versionada é suficiente para a banca. [Acesso ao GitHub pelo Streamlit](https://docs.streamlit.io/deploy/streamlit-community-cloud/get-started/connect-your-github-account) · [Implantação](https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/deploy)
3. Registre URL efetiva, coordenadas, Python e horário pelos logs administrativos. A confirmação do SHA exige evidência do checkout em execução. Se o log mostrar só a branch, registre o SHA servido como indeterminado. [Logs do Community Cloud](https://docs.streamlit.io/deploy/streamlit-community-cloud/manage-your-app#cloud-logs)
4. Em sessão sem login, confirme carregamento e as três abas. No Explorador, alterne as hipóteses, 24 h e 48 h, e emita consultas de 2025 e retrospectiva 2026. Confira a identificação de 1.420 emissões em 22 meses quando descrita para toda a amostra e a contagem do recorte selecionado. Exercite a exportação de uma emissão.
5. Em Desempenho, confira redução visível, sinal, N/D, sensibilidade e pares comuns. Valide o caso de Ano-Novo de 48 h UTC e alterne entre o XGBoost selecionado e as alternativas na validação. Em Sazonalidade, confira dupla escala, datas civis distintas, calendário raro e rótulo regional. Registre erros de carregamento, renderização ou acesso no checklist.
6. Promova `dev` por PR com merge convencional após homologação do candidato, revisão do grupo e CI verde. Confirme o SHA de `main`, repita os testes essenciais e sincronize `dev` sem reescrever histórico. A aprovação técnica não encerra as pendências científicas descritas em [Pendências do grupo](PENDENCIAS_GRUPO.md). Antes de apresentar os resultados, o grupo deve aceitar a delimitação acadêmica e explicitar as pendências.
7. Preserve a publicação ativa durante a homologação. Se houver troca de endereço, valide o acesso e o commit no novo app durante a janela acordada. Mantenha o endereço paralelo como alternativa e deixe a publicação anterior disponível até confirmar a substituição. A troca de branch ou repositório exige nova implantação. Crie um app separado para manter o anterior acessível durante a migração. [Mudança de coordenadas no Community Cloud](https://docs.streamlit.io/deploy/streamlit-community-cloud/manage-your-app/rename-your-app)

### Revisão no log do servidor

Em **Manage app → Download log**, procure a linha `monitor_revisao sha=<SHA completo> rastreados=limpo` depois da primeira sessão renderizada pelo processo. Confirme o SHA esperado no GitHub e registre o horário do log. O campo `rastreados` refere-se a alterações de arquivos rastreados. Um estado `modificado` ou `indeterminado` impede atestar um checkout limpo. Se o Git ou o checkout estiver indisponível na nuvem, a aplicação informa `sha=indeterminado`. [Logs do Community Cloud](https://docs.streamlit.io/deploy/streamlit-community-cloud/manage-your-app#cloud-logs)

Caso o ambiente não exponha o Git, uma alternativa para avaliação é comparar um SHA-256 calculado sobre os arquivos executáveis, dados e dependências efetivamente servidos com um inventário ordenado e atestado pela CI do candidato. Essa comparação comprova igualdade do conteúdo coberto com a referência da CI. Árvores idênticas podem pertencer a commits diferentes, então o SHA do checkout seguiria indeterminado.

### Registro de homologação

| Campo | Registro |
| --- | --- |
| Branch e commit a homologar | `dev` em `b49e49369caa7f9e2961d06727844cb7d1265bc2`. Logs registram clonagem, busca da branch e Python 3.13.18. SHA servido indeterminado. |
| URL paralela e visibilidade | Em 02/12/2026, acesso sem login confirmado nas três abas das 20h56 às 21h00 (São Paulo). O campo Secrets estava vazio na consulta administrativa. [App paralelo](https://monitor-de-previsao-homologacao.streamlit.app/) |
| Resultado do roteiro de dados | Desktop e viewport de 390 × 844, V5 de 24 h e 48 h, filtros UTC e São Paulo, retrospectiva de 2026, referências, XGBoost, N/D, Ano-Novo e calendário exercitados sem login. Cinco CSVs conferidos. A exportação da tabela do calendário ficou sem arquivo confirmado. |
| Aceite do grupo e data | Em aberto |
| Plano de troca e contingência | Manter app ativo até validar a substituta |

## Previsões completas V1 e V5

1. Confirme a autorização de distribuição dos arquivos derivados e qualquer artefato legado. O acervo integral exige origem HTTPS e política aprovada para destinos finais, incluindo redirecionamentos. Antes de usar uma fonte com campos textuais externos em exportações para planilhas, aprove também a política para esses campos. A integração atual usa objetos HTTPS sem cabeçalho de autenticação personalizado.
2. Disponibilize sob um mesmo prefixo HTTPS o `index.json` e as 88 partições Parquet, conforme o [inventário da integração](INTEGRACAO_VERSOES.md#hospedagem). Acrescente o `painel.zip` caso a distribuição da V1 também tenha sido autorizada. Use os nomes do índice e mantenha os CSVs grandes fora do Git.
3. Em **Advanced settings → Secrets**, informe a URL base e o SHA-256 do índice para o pacote escolhido. Use as chaves no nível superior e deixe `ENERGY_FORECAST_DETAIL_DIR` ausente na nuvem quando o acervo estiver em HTTPS. [Configuração de segredos no Community Cloud](https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/secrets-management)

```toml
ENERGY_FORECAST_DETAIL_URL = "https://<endereco-aprovado>/<prefixo-do-pacote>"
ENERGY_FORECAST_DETAIL_SHA256 = "<sha256-do-index.json-publicado>"
```

Caso o destino sirva apenas a V5 integral, acrescente `ENERGY_FORECAST_DETAIL_HAS_LEGACY = false`. O painel conserva as métricas agregadas da V1 e só oferece o detalhe V1 onde o ZIP legado está configurado.

4. Verifique pelo app hospedado uma emissão V5 de 24 h e uma de 48 h fora da amostra e as duas hipóteses. Se o ZIP legado estiver configurado, teste também uma emissão V1. Confira a exportação, os gráficos e os logs. O serviço busca o índice, a partição selecionada e, quando solicitado, o ZIP V1. Cada artefato remoto é confrontado com seu SHA-256.
5. Para voltar à amostra V5, retire as duas chaves da fonte HTTPS e reinicie o app. A indisponibilidade de uma fonte remota já configurada produz aviso de erro, de forma que a amostra não pareça uma consulta integral bem-sucedida.

### Atualização e cache do catálogo

Mantenha cada pacote imutável. Gere o novo índice e seus SHA-256 a partir dos artefatos aprovados e publique em outro diretório ou prefixo versionado. Atualize a origem e o hash em conjunto e reinicie o processo Streamlit para invalidar caches de catálogo, arquivos e seleção. Verifique uma partição do novo índice, as métricas globais, a exportação e os logs antes de promover. Para a amostra versionada, a unidade de atualização é o checkout do commit aprovado.

O app publica mensagens genéricas em caso de falha. Os detalhes ficam nos logs do processo e a configuração versionada usa `client.showErrorDetails = "none"` para exceções não tratadas. Restrinja os logs às pessoas responsáveis. Ao compartilhar evidências, registre o SHA e a categoria do erro e oculte caminhos locais, parâmetros de origem e segredos.

## Verificação em checkout limpo

```sh
python -m pip install -r requirements-dev.txt
python -m pip check
python scripts/check_public_bundle.py --git-index
python -m services.demo_data
python -m pytest -q -W error::DeprecationWarning -W error::SyntaxWarning
python scripts/smoke_startup.py
```

As fixtures são geradas somente para testes. O smoke verifica HTTP e as três rotas. Os testes de integração exercitam a interface, a amostra do checkout e a leitura seletiva da fonte HTTPS simulada. O CI em Ubuntu e Windows valida o código, enquanto a execução no Community Cloud requer a verificação do endereço e dos dados configurados naquele app.

## Leitor municipal

A amostra e o acervo integral desta entrega são regionais. A pesquisa com alvo municipal continua pendente de uma série comprovadamente municipal, com fonte, unidade, fuso e autorização de uso registrados. Um eventual pacote municipal deve ser validado conforme os [contratos de integração](INTEGRACAO_MODELOS.md). Clima e calendário do Rio servem como contexto do catálogo regional.

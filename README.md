# GuardiAI | DIO Agent para cibersegurança

O que mais me interessou nesse último projeto do bootcamp Santander da DIO foi a ideia de criar uma IA especializada em cibersegurança. Pra ver se o GuardiAI ia se comportar do jeito que eu imaginava, fiz uma pergunta bem curta. Tenho um Ubuntu de laboratório exposto na internet. Como avalio o risco?

Eu queria ver se ele ia sair passando comandos sem saber o que tinha na máquina. Ele perguntou se eu tinha autorização, o que rodava ali e se havia dados reais. E parou pra esperar a resposta.

![Perguntas do GuardiAI sobre o Ubuntu](images/ubuntu.png)

## Até conseguir conversar com o Hermes

Usei o Ubuntu pelo WSL no Windows. Logo na instalação faltou uma biblioteca chamada `libatomic1`. Depois de atualizar a lista de pacotes e instalar a biblioteca, consegui terminar a instalação. Aí veio a parte que deu mais trabalho pra mim, o login.

O PowerShell mostrava um código, mas quando abri o link descobri que o login por código de dispositivo estava desativado na minha conta. Tentei a autorização pelo navegador. Como o link não abriu sozinho, precisei copiar aquele endereço enorme do terminal. Quando apareceu “Autorização recebida”, voltei ao Ubuntu pra conferir se o Hermes também tinha reconhecido a conta.

Achei que já dava pra começar. Na primeira pergunta, o provedor recusou o modelo escolhido. Dessa vez o login estava certo. Foi só depois de conferir os modelos disponíveis na conta e escolher um deles que consegui conversar com o GuardiAI. Se acontecer de novo, já sei que vale conferir o login e o modelo separadamente.

## O que mudei no agente

Parti do [DIO Agent](https://github.com/digitalinnovationone/dio-agent). Pra especializar o agente, escrevi as orientações nos arquivos do projeto, sem treinar um modelo.

- No [AGENTS.md](AGENTS.md), incluí a análise de risco na tabela que indica quando usar cada habilidade.
- Na [persona](agent/persona.md), dei ao GuardiAI o papel de mentor de segurança de aplicações.
- No [roteiro da habilidade](skills/vulnerability-analysis/SKILL.md), defini o que perguntar antes de propor uma correção. Também escrevi um [guia curto](skills/vulnerability-analysis/README.md) pra quem for testar.
- Em [fundamentos de segurança](agent/knowledge/security-basics.md), reuni os conceitos e a tabela que cruza impacto e probabilidade.

Minha melhoria foi usar o mesmo formato de análise em cada caso. Assim dá pra comparar duas respostas e entender por que o risco mudou. Por exemplo, se eu disser que o servidor é de laboratório, ainda falta saber se alguém colocou uma cópia de dados reais nele. Isso muda bastante o prejuízo que um vazamento poderia causar.

## O que um sobrenome tem a ver com SQL?

Um dos testes usa o sobrenome D'Ávila. Aquele apóstrofo faz parte do nome, mas também tem significado em SQL. Se o programa montar a consulta juntando pedaços de texto com o que a pessoa digitou, pode acabar confundindo os dados com o próprio comando. É aí que entra o risco de SQL Injection.

Se eu tivesse testado só com Ana, teria achado que as duas versões funcionavam igual. Foi quando usei D'Ávila que apareceu a diferença.

| Nome | SQL montado por concatenação | Consulta parametrizada |
| --- | --- | --- |
| Ana | Encontrou o cadastro 1 | Encontrou o cadastro 1 |
| D'Ávila | Erro de sintaxe | Encontrou o cadastro 2 |

Pra fazer essa comparação, reproduzi a montagem vulnerável só na busca de dois nomes fixos em [comparar.py](comparar.py). O login continua usando parâmetros. O [resultado](evidencias/comparacao.txt) mostra uma falha na montagem da consulta. Não houve acesso indevido.

Na [revisão da comparação](evidencias/revisao.txt), o GuardiAI também apontou que faltam informações pra avaliar o risco fora desse laboratório.

![Resultado das duas consultas](images/comparacao.png)

No [app.py](app.py), o lugar do nome é marcado com um ponto de interrogação. O Python passa o valor separado da consulta. Nos [testes](test_app.py), o SQLite encontrou tanto Ana quanto D'Ávila e não retornou nenhum cadastro pra Caio. Dá pra conferir a [saída do terminal](evidencias/testes.txt).

Encontrar o nome no banco foi só a primeira parte. Se eu digitar o nome certo e errar a senha, o que acontece? Foi essa a dúvida que virou mais quatro testes de login.

A cada rodada, o teste inventa uma senha e cria um cadastro temporário. O banco guarda um valor aleatório chamado *salt* e o resultado de aplicar scrypt à senha com esse salt. Na hora do login, a função refaz a conta com a senha informada e compara os resultados.

Nos sete testes, D'Ávila conseguiu entrar com a senha certa. A senha errada, a senha em branco e o nome que não existia ficaram de fora. O teste do apóstrofo sozinho não prova que toda a aplicação é segura. Por isso também vale olhar as duas consultas no código e conferir que o nome é passado como parâmetro nas duas.

O exercício termina nessa verificação local. Não tem página web nem sessão de usuário.

A técnica [T1190 do MITRE ATT&CK](https://attack.mitre.org/techniques/T1190/) faria sentido se alguém explorasse uma aplicação exposta ao público pra conseguir acesso inicial. Aqui o banco só existe na memória durante os testes. Não houve um ataque observado.

## Como testar

No Ubuntu com Python 3, abra o terminal na pasta deste README e rode os testes locais.

~~~bash
python3 comparar.py
python3 -m unittest -v test_app
~~~

Pra usar o agente, siga o [guia de instalação do Hermes](https://hermes-agent.nousresearch.com/docs/getting-started/installation/). Abra o terminal na pasta que contém o `AGENTS.md`. Usei o ChatGPT/Codex. Se precisar entrar pelo navegador como eu fiz, o comando é `hermes auth add openai-codex --type oauth --browser`.

Escolha um modelo disponível na sua conta com `hermes model`. Depois rode `hermes` nessa mesma pasta. Nos meus testes usei o modelo `gpt-6-sol`.

Pra repetir as conversas, abra uma sessão nova pra cada pergunta. Os textos estão no começo dos registros sobre [Ubuntu](evidencias/ubuntu.txt), [login](evidencias/consulta.txt) e [comparação das consultas](evidencias/revisao.txt).

## O que percebi na revisão

Eu disse ao GuardiAI que só eu tinha acesso ao banco. Ele conseguiu conferir no código como eu fazia a consulta, mas não tinha como confirmar quem usava a máquina. Por isso deixou a probabilidade e a severidade em aberto. Foi aí que entendi por que fazia sentido perguntar sobre o ambiente antes de dar uma nota pro risco.

Deixei outras perguntas no [caderno](caderno.md) pra retomar depois.

## Prints do terminal

Os prints da comparação e dos testes mostram o Python rodando no Ubuntu. Nos outros três, abri no terminal as conversas que salvei do Hermes. O comando `fold` só quebra as linhas pra facilitar a leitura.

![Revisão da comparação](images/revisao.png)

![Revisão do login](images/consulta.png)

![Sete testes executados no Ubuntu](images/testes.png)

[Guia original do DIO Agent](README-base.md) · [Parâmetros no SQLite com Python](https://docs.python.org/3/library/sqlite3.html#how-to-use-placeholders-to-bind-values-in-sql-queries)

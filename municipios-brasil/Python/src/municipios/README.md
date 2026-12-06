1) config.py centraliza as configurações do projeto, incluindo os dados de conexão com PostgreSQL e o endereço da API do IBGE. Os métodos os.getenv() recuperam as variáveis do environment
   criado, load_dotenv() carrega essas configurações.

2) extract.py busca os dados na API do IBGE. É utilizado um método requests.get() para realizar uma requisição à API, response.json() converte a resposta pra uma estrutura Python,
   .append() organiza os registros, e esses registros são armazenados em um DataFrame.

3) transform.py realiza a limpeza e extração dos dados obtidos. É usado principalmente o método strip() para remover espaços vazios e duplicados.

4) load.py recebe um DataFrame tratado e insere seus registros no PostgreSQL. ON CONFLICT é usado para evitar erros de chave duplicada em execução dupla do pipeline.

5) pipeline.py coordena o processo de integração do ETL (Extract, Transform e Load). Extract extrai os municípios da API do IBGE, Transform padroniza os dados, Load carrega o registro
   no banco PostgreSQL.

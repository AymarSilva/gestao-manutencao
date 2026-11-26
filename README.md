# Gestão de Manutenção

Aplicação acadêmica de gerenciamento de equipamentos, técnicos e manutenções, desenvolvida para a disciplina de Banco de Dados da FAESA. O sistema usa MongoDB; o Oracle é mantido como banco de origem para a migração dos dados da versão anterior do projeto.

## Funcionalidades

- Cadastro, consulta, edição e exclusão de equipamentos, técnicos e manutenções.
- Preservação dos relacionamentos entre as três coleções.
- Relatório de custos e quantidade de manutenções por equipamento, com agregação MongoDB.
- Histórico detalhado de manutenções, com junções (`$lookup`) entre coleções.
- Painel inicial com os nomes dos integrantes e a quantidade de documentos em cada coleção.
- Migração repetível dos dados de `EQUIPAMENTO`, `TECNICO` e `MANUTENCAO` do Oracle para o MongoDB.

## Tecnologias

- Python 3, Flask e PyMongo.
- MongoDB (banco principal da aplicação).
- Oracle Database XE 21c e `oracledb` (origem da migração).
- HTML e CSS.

## Estrutura

- `app.py`: aplicação Flask.
- `config.py`: configuração por variáveis de ambiente para Oracle e MongoDB.
- `models/`: operações MongoDB usadas pela aplicação e pelos relatórios.
- `controllers/` e `templates/`: rotas e interface web.
- `migrar_oracle_mongodb.py`: ponto de entrada para executar a migração.
- `migracao/`: leitura Oracle, preparação do MongoDB e conversores por entidade.
- `mongodb/criar_colecoes.js`: script `mongosh` para criar as coleções e índices.
- `docs/DER_Gestao_de_Manutencao.pdf`: diagrama relacional entregue com o projeto.
- `docs/diagrama_relacional.mmd`: fonte editável do diagrama.
- `sql/criar_tabelas.sql`: esquema Oracle da versão anterior/origem.

## Preparar o ambiente Linux

### 1. Iniciar o MongoDB

Use o MongoDB disponibilizado pelo ambiente ou inicie uma instância local de desenvolvimento:

```bash
docker run --name gestao-manutencao-mongo -p 27017:27017 -d mongo:7
```

O padrão de conexão é `mongodb://localhost:27017`, com o banco `gestao_manutencao`. Para usar outro endereço ou banco, configure:

```bash
export MONGO_URI='mongodb://localhost:27017'
export MONGO_DATABASE='gestao_manutencao'
```

### 2. Instalar as dependências

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

O arquivo de dependências inclui `Flask`, `pymongo` e `oracledb`. O driver Oracle
é carregado somente ao executar a migração; o aplicativo web usa MongoDB.

### 3. Criar as coleções

O aplicativo e o processo de migração criam as coleções e os índices necessários automaticamente. Para executar também o script de criação explicitamente:

```bash
mongosh 'mongodb://localhost:27017/gestao_manutencao' mongodb/criar_colecoes.js
```

### 4. Migrar os dados Oracle (se aplicável)

Inicie o Oracle XE 21c e configure as credenciais da origem. A senha é lida do ambiente e não deve ser gravada no código:

```bash
export ORACLE_USER='labdatabase'
export ORACLE_DSN='localhost:1521/XEPDB1'
read -s -p 'Senha Oracle: ' ORACLE_PASSWORD
export ORACLE_PASSWORD
echo
python teste_config.py
```

Com a conexão Oracle confirmada, execute:

```bash
python migrar_oracle_mongodb.py
```

O processo preserva os IDs Oracle como `_id`, mantém as referências entre manutenções, equipamentos e técnicos, e pode ser repetido: documentos com o mesmo ID são substituídos, não duplicados. A migração valida as referências antes de gravar no MongoDB e remove documentos que já não existem na origem, sincronizando cada coleção com a Oracle.

### 5. Verificar e iniciar

```bash
python teste_mongodb.py
python app.py
```

Acesse `http://127.0.0.1:5000`. O aplicativo usa o MongoDB e não precisa do Oracle depois que a migração estiver concluída. A conexão Oracle é necessária somente para executar novamente a migração.

## Modelo de dados e relatórios

O projeto mantém três coleções com relacionamentos por identificadores:

- `EQUIPAMENTO`: `_id`, `nome`, `modelo`, `numero_serie` e `status`.
- `TECNICO`: `_id`, `nome` e `especialidade`.
- `MANUTENCAO`: `_id`, `id_equipamento`, `id_tecnico`, `data_manutencao`, `descricao` e `custo`.

Cada manutenção referencia um equipamento e um técnico. Índices garantem a unicidade do número de série e aceleram as consultas das referências. Equipamentos e técnicos com manutenções vinculadas não podem ser excluídos.

O diagrama relacional está em [docs/DER_Gestao_de_Manutencao.pdf](docs/DER_Gestao_de_Manutencao.pdf); a criação do banco principal está em [mongodb/criar_colecoes.js](mongodb/criar_colecoes.js).

O sistema mantém três entidades, opção compatível com o edital, que recomenda não ultrapassar duas. A cardinalidade está registrada no diagrama: cada manutenção se relaciona a um equipamento e a um técnico; ambos podem ter várias manutenções.

O integrador da migração está em `migrar_oracle_mongodb.py`; seus utilitários ficam em `migracao/`. Os nomes dos arquivos são estáveis e independentes da divisão entre integrantes.

## Integrantes e disciplina

- **Disciplina:** Banco de Dados
- **Instituição:** FAESA
- **Professor:** Howard Roatti
- Aymar Antônio Silva
- Christopher Soares Nascimento
- Lara Gabrielly da Conceição
- Nathan Lacerda do Nascimento
- Valdineide Schunk

## Demonstração

O vídeo existente demonstra a versão anterior do projeto: [Vídeo de demonstração](https://youtu.be/S5Q_U3FrOrE). Ele não comprova a aplicação atual com MongoDB. Grave uma nova demonstração com objetivo do sistema e passo a passo de todos os menus antes da entrega final e inclua o link atualizado aqui.

## Entrega e contribuições

O edital também exige que o repositório GitHub contenha o diagrama, os fontes, o script de criação das coleções, o README Linux e o vídeo demonstrativo. Para a entrega no AVA, publique o link do repositório e um relatório com as contribuições reais de cada integrante. A tabela de divisão acima é uma proposta de organização dos módulos de migração e não substitui esse relatório nem comprova autoria individual.

O arquivo `executar_sql.py` pertence à preparação do Oracle de origem da versão anterior (C2); não é necessário para executar a aplicação MongoDB. A instalação documentada usa `requirements.txt`.

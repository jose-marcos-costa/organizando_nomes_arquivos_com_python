# 🐍 Automatização da Criação e Renomeação dos Desafios – Python 3 Mundo 2

Este script em **Python** foi desenvolvido para **automatizar o processo de criação e renomeação dos arquivos de desafios** do curso **Python 3 – Mundo 1 (Curso em Vídeo, Gustavo Guanabara)**.

## 🎯 Objetivo

Facilitar a organização dos arquivos de desafios, atribuindo a cada um um **nome descritivo e padronizado** com base nas informações contidas em um arquivo `.csv`.

Antes da automação, os desafios eram nomeados apenas com números (ex: `desafio001.py`).  
Após a execução do script, eles passam a seguir o formato:

```
desafio001-nome_do_desafio.py
```

Isso torna o repositório mais legível e facilita encontrar desafios específicos.

---

## ⚙️ Como o script funciona

1. **Importação de módulos**  
   O script utiliza os módulos nativos `os` e `csv` para manipulação de arquivos e leitura do CSV.

2. **Leitura do arquivo CSV**  
   O arquivo `desafios_python_mundo1.csv` contém os nomes descritivos dos desafios.  
   Cada linha deve seguir o formato:

   ```
   001_variáveis
   002_entrada_de_dados
   003_soma_simples
   ...
   ```

   O script cria um **dicionário** (`dicionario`) onde:
   - A chave é o número do desafio (`001`)
   - O valor é o nome do desafio (`variáveis`)

3. **Listagem e renomeação dos arquivos**  
   O script percorre todos os arquivos dentro da pasta `./desafios/`, renomeando-os conforme o dicionário gerado.

   Exemplo de transformação:
   ```
   Antes: desafio001.py
   Depois: desafio001-variaveis.py
   ```

4. **Controle de exceções**  
   O script trata automaticamente casos em que o nome do arquivo original possui sufixos adicionais, garantindo que nenhum arquivo seja sobrescrito acidentalmente.

---

## 🧩 Estrutura do projeto

```
.
├── desafios/
│   ├── desafio001.py
│   ├── desafio002.py
│   ├── ...
│
├── desafios_python_mundo1.csv
├── README.md
└── renomear_desafios.py   ← este script
```

---

## 🚀 Como usar

1. Certifique-se de ter o Python 3 instalado.  
2. Crie a pasta `desafios` e coloque dentro dela os arquivos dos desafios originais.  
3. Crie o arquivo `desafios_python_mundo1.csv` com as descrições dos desafios.  
4. Execute o script:

   ```bash
   python renomear_desafios.py
   ```

5. Confira os arquivos renomeados dentro da pasta `desafios/`.

---

## 💡 Exemplo prático

### Arquivo CSV
```
001_olá_mundo
002_entrada_e_saida
003_operadores_aritmeticos
```

### Antes da execução
```
desafio001.py
desafio002.py
desafio003.py
```

### Depois da execução
```
desafio001-olá_mundo.py
desafio002-entrada_e_saida.py
desafio003-operadores_aritmeticos.py
```

---

## 🧠 Aprendizados envolvidos

- Manipulação de arquivos e diretórios (`os.listdir`, `os.rename`)
- Leitura de arquivos CSV (`csv.reader`)
- Estrutura de dicionários no Python
- Automação de tarefas repetitivas
- Organização de código em projetos educacionais

---

## ✍️ Autor

**José Marcos Costa**  
Engenheiro de Controle e Automação em transição para a área de Dados.  
Apaixonado por aprender, automatizar e compartilhar conhecimento.

📎 [LinkedIn](https://www.linkedin.com/in/jose-marcos-costa-618160152/)  
📎 [GitHub](https://github.com/josemarcoscosta)

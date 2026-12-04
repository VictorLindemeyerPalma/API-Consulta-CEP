Consulta de CEP / Brazilian ZIP Code Lookup

🌐 Idioma / Language: 🇧🇷 Português · 🇺🇸 English

[Adicione aqui um print da interface / Add a screenshot of the interface here: salve em / save as docs/interface.png e use / and use ![Interface](docs/interface.png)]

🇧🇷 Português

Aplicação modular em Python que valida um CEP, consulta a API REST pública ViaCEP e exibe o endereço formatado. Possui interface gráfica (CustomTkinter) com tema escuro.

Funcionalidades
Campo para digitar o CEP, com busca pelo botão Consultar ou pela tecla Enter
Validação do CEP antes da consulta (campo vazio ou CEP inválido exibem uma mensagem)
Consulta de endereço na API ViaCEP
Feedback visual por cor: vermelho para erro, verde para sucesso e amarelo quando o CEP não é encontrado
Exibição de logradouro, bairro, cidade/UF e CEP
Tema escuro com paleta amarelo e azul, definida em um único dicionário (TEMA), o que facilita trocar as cores
Tecnologias
Python 3
Requests para as chamadas HTTP e o tratamento de exceções
CustomTkinter para a interface gráfica
API REST ViaCEP
Estrutura do projeto

O projeto é dividido em componentes, cada um com uma responsabilidade:

Arquivo	Responsabilidade
Interface.py	Interface gráfica (CustomTkinter): campo de busca, botão e exibição do resultado
validacao.py	Valida o CEP informado (validacao_cep)
consulta.py	Consulta a API ViaCEP e trata falhas de requisição (consulta_cep)
[nome-do-arquivo-principal.py]	Orquestrador da versão em terminal

Como a validação e a consulta ficam em módulos separados, a interface gráfica reaproveita a mesma lógica da versão em terminal, sem duplicar código.

Como executar
Clone o repositório:
bash
git clone https://github.com/VictorLindemeyerPalma/API-Consulta-CEP.git
cd API-Consulta-CEP
Instale as dependências:
bash
pip install requests customtkinter
Execute a interface gráfica:
bash
python Interface.py

Para usar a versão em terminal: python [nome-do-arquivo-principal.py]

Como funciona
A pessoa digita o CEP e clica em Consultar (ou aperta Enter).
validacao_cep verifica se o CEP é válido. Se não for, a interface mostra o erro.
consulta_cep busca o endereço na ViaCEP.
Se o endereço for encontrado, a interface exibe logradouro, bairro, cidade/UF e CEP. Se não, avisa que o CEP não foi encontrado.
Exemplo de uso

[Cole aqui um exemplo real: o CEP digitado e o resultado que aparece na tela]

Próximos passos
[ ] Executar a consulta em segundo plano (threads), para a janela não travar enquanto espera a resposta da API
[ ] Adicionar testes automatizados com pytest
[ ] Criar uma API própria (FastAPI ou Flask) que exponha a consulta de CEP
[ ] Adicionar cache para evitar consultas repetidas
Autor

Victor Lindemeyer Palma Estudante de Engenharia de Software (UniLaSalle Canoas)

LinkedIn · GitHub

🇺🇸 English

Modular Python application that validates a Brazilian ZIP code (CEP), queries the public ViaCEP REST API and displays the formatted address. It includes a dark-themed graphical interface built with CustomTkinter.

Features
Input field for the ZIP code, with search through the Consultar (Search) button or the Enter key
ZIP code validation before the request (an empty field or an invalid ZIP code shows a message)
Address lookup through the ViaCEP API
Color-coded visual feedback: red for errors, green for success and yellow when the ZIP code is not found
Display of street, neighborhood, city/state and ZIP code
Dark theme with a yellow and blue palette, defined in a single dictionary (TEMA), which makes the colors easy to change
Tech stack
Python 3
Requests for HTTP calls and exception handling
CustomTkinter for the graphical interface
ViaCEP REST API
Project structure

The project is split into components, each with a single responsibility:

File	Responsibility
Interface.py	Graphical interface (CustomTkinter): search field, button and result display
validacao.py	Validates the ZIP code input (validacao_cep)
consulta.py	Queries the ViaCEP API and handles request failures (consulta_cep)
[main-file-name.py]	Orchestrator of the terminal version

Because validation and lookup live in separate modules, the graphical interface reuses the same logic as the terminal version, with no duplicated code.

How to run
Clone the repository:
bash
git clone https://github.com/VictorLindemeyerPalma/API-Consulta-CEP.git
cd API-Consulta-CEP
Install the dependencies:
bash
pip install requests customtkinter
Run the graphical interface:
bash
python Interface.py

To use the terminal version: python [main-file-name.py]

How it works
The user types the ZIP code and clicks Consultar (or presses Enter).
validacao_cep checks whether the ZIP code is valid. If not, the interface shows the error.
consulta_cep fetches the address from ViaCEP.
If the address is found, the interface displays street, neighborhood, city/state and ZIP code. Otherwise, it reports that the ZIP code was not found.
Usage example

[Paste a real example here: the ZIP code typed and the result shown on screen]

Next steps
[ ] Run the request in a background thread, so the window does not freeze while waiting for the API response
[ ] Add automated tests with pytest
[ ] Build a custom API (FastAPI or Flask) that exposes the ZIP code lookup
[ ] Add caching to avoid repeated requests
Author

Victor Lindemeyer Palma Software Engineering student (UniLaSalle Canoas)

LinkedIn · GitHub

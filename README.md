# Relatório de Implementação das Funcionalidades

## I. Manter o cadastro de clientes e profissionais

**Objetivo:** Permitir que os usuários adicionem uma foto ao realizar o cadastro de clientes e profissionais.

### Alterações realizadas

- **Cadastro de clientes:**
  - **Alterações feitas:** Adicionamos o atributo `foto` nas chamadas da classe `Cliente` e utilizamos o componente `st.file_uploader` para permitir que o usuário selecione uma imagem durante o cadastro. Também utilizamos o parâmetro `type` para restringir os arquivos selecionados aos formatos de imagem permitidos. Após alguns erros, adicionamos uma verificação antes de chamar as funções de inserir e atualizar do `Service`: `foto = foto.name if foto else None`. Essa verificação testa se existe uma foto selecionada. Caso exista, atribui o nome do arquivo à variável `foto`; caso contrário, atribui `None`, evitando erros ao enviar o valor para o banco de dados. Também adicionamos `from dao_sql.database import Database`, `Database.abrir()` e `Database.criar_tabelas()`. Essas instruções importam a classe responsável pelo banco de dados, abrem a conexão e criam as tabelas necessárias, caso ainda não existam.
  - **Arquivos modificados:**
    - clientedao.py;
    - cliente.py;
    - manterclienteui.py;
    - perfilclienteui.py;
    - database.py;
    - index.py;
    - service.py
      
- **Cadastro de profissionais:**
  - **Alterações feitas:** Adicionamos o atributo `foto` nas chamadas da classe `Profissional` e utilizamos o componente `st.file_uploader` para permitir que o usuário selecione uma imagem durante o cadastro. Também utilizamos o parâmetro `type` para restringir os arquivos selecionados aos formatos de imagem permitidos.
  - **Arquivos modificados:**
    - profissionaldao.py;
    - profissional.py;
    - manterprofissionalui.py;
    - perfilprofissionalui.py;
    - database.py;
    - index.py;
    - service.py

### Resultado

Após as alterações, o cadastro de clientes e profissionais passou a permitir o envio de uma foto durante o preenchimento do formulário. A imagem selecionada é armazenada junto às informações do usuário, ficando associada ao seu cadastro no sistema.

---

## II. Visualizar perfil

**Objetivo:** Permitir que os usuários visualizem suas informações de perfil e possam visualizar ou alterar sua foto.

### Alterações realizadas

- **Alterações feitas:** Adaptamos as telas de perfil de clientes e profissionais para exibir a foto cadastrada. Também adicionamos a possibilidade de selecionar uma nova imagem para atualizar a foto do perfil.
- **Arquivos modificados:**
  - perfilclienteui.py
  - perfilprofissionalui.py

### Resultado

Após as alterações, os clientes e profissionais conseguem visualizar a foto associada ao seu perfil e selecionar uma nova imagem para substituí-la.

---

## III. Totalizar atendimentos dos profissionais

**Objetivo:** Permitir que o administrador consulte a quantidade de atendimentos realizados por cada profissional em um determinado período.

### Alterações realizadas

- **DAO:** Adicionamos uma consulta SQL utilizando `INNER JOIN` para relacionar as tabelas de atendimento, horário e profissional. Também utilizamos `COUNT` para contar os atendimentos e `GROUP BY` para agrupar os resultados por profissional.
- **Service:** Criamos o método `atendimento_totalizar(inicio, fim)`, que percorre os atendimentos cadastrados, verifica quais estão dentro do período informado e identifica o profissional responsável por cada um. Utilizamos um dicionário para contar os atendimentos de cada profissional e organizamos os resultados em ordem decrescente de quantidade.
- **Interface:** Criamos campos para selecionar a data inicial e a data final. Também adicionamos o botão "Totalizar", uma verificação para impedir que a data inicial seja maior que a final e uma mensagem caso nenhum atendimento seja encontrado. Para apresentar os resultados, utilizamos o Pandas para criar uma tabela e o `st.bar_chart()` para gerar um gráfico de barras.
- **Arquivos modificados:**
  - atendimentodao.py;
  - index.py;
  - service.py;
  - totalizaratendimentosui.py

### Resultado

Após as alterações, o administrador consegue selecionar um período e visualizar a quantidade de atendimentos realizados por cada profissional em uma tabela e em um gráfico de barras. Caso nenhum atendimento seja encontrado, o sistema exibe uma mensagem de aviso.

---

## IV. Totalizar meus atendimentos

**Objetivo:** Permitir que o profissional consulte a quantidade de atendimentos realizados por tipo de serviço em um determinado período.

### Alterações realizadas

- **DAO:** Adaptamos a consulta SQL da funcionalidade anterior, alterando o relacionamento com a tabela de profissional para a tabela de serviço. Utilizamos `COUNT` para contar os atendimentos e `GROUP BY` para agrupar os resultados pela descrição de cada serviço.
- **Service:** Criamos o método `meusatendimento_totalizar(inicio, fim)`, seguindo a estrutura do método anterior. A principal alteração foi buscar o serviço relacionado a cada atendimento e utilizar sua descrição para realizar a contagem. Os resultados também são organizados em ordem decrescente de quantidade.
- **Interface:** Mantivemos a estrutura da funcionalidade anterior, com campos para selecionar as datas, botão para totalizar, validação do período e mensagem caso nenhum atendimento seja encontrado. Os resultados são apresentados em uma tabela e em um gráfico de barras, utilizando Pandas e `st.bar_chart()`.
- **Arquivos modificados:**
  - atendimentodao.py;
  - index.py;
  - service.py;
  - totalizarmeusatendimentosui.py

### Resultado

Após as alterações, o profissional consegue selecionar um período e visualizar a quantidade de atendimentos por tipo de serviço em uma tabela e em um gráfico de barras. Caso nenhum atendimento seja encontrado, o sistema exibe uma mensagem de aviso.

---

## V. Mostrar agenda da semana

**Objetivo:** Permitir que o administrador visualize todos os horários agendados nos próximos sete dias, incluindo o dia atual.

### Alterações realizadas

- **Interface:** Criamos a interface `MostrarAgendaSemanaUI` para exibir a agenda da semana. Utilizamos o método `Service.horario_mostrar_agenda_semana()` para buscar os horários e percorremos os resultados para obter as informações relacionadas de cada cliente, serviço e profissional por meio de seus respectivos IDs. Em seguida, organizamos essas informações em um dicionário, transformamos os dados em um DataFrame utilizando o Pandas e exibimos tudo em uma tabela com `st.dataframe(df)`.
- Também adicionamos o botão "Visualizar" para que o administrador possa consultar a agenda. Caso não existam horários, o sistema exibe uma mensagem informando que nenhum horário foi encontrado.
- **Arquivos modificados:**
  - index.py;
  - service.py;
  - mostraragendasemanaui.py

### Resultado

Após as alterações, o administrador consegue visualizar os horários da agenda semanal em uma tabela, contendo o ID, a data, o status de confirmação, o nome do cliente, a descrição do serviço e o nome do profissional responsável. Caso não existam horários, o sistema informa que nenhum horário foi encontrado.

---

## VI. Nova funcionalidade — Listar serviços agendados

**Objetivo:** Permitir que o usuário visualize os serviços que possuem agendamentos confirmados no sistema.

### Alterações realizadas

- **Interface:** Criamos a interface `ListarServicosAgendadosUI` para listar os horários cadastrados. Utilizamos `Service.horario_listar()` para buscar os horários e percorremos os resultados para obter as informações relacionadas de cada cliente, serviço e profissional por meio de seus respectivos IDs.
- Adicionamos uma condição para verificar se o horário está confirmado (`obj.get_confirmado() == True`), exibindo na tabela apenas os horários confirmados. Em seguida, organizamos os dados em um dicionário, transformamos em um DataFrame utilizando o Pandas e exibimos os resultados com `st.dataframe(df)`.
- Caso não existam horários cadastrados, o sistema exibe uma mensagem informando que nenhum horário foi encontrado.
- **Arquivos modificados:**
  - index.py;
  - service.py;
  - listarservicosagendadosui.py

### Resultado

Após as alterações, o usuário consegue visualizar uma tabela com os serviços que possuem horários confirmados, incluindo o ID do horário, a data, o status de confirmação, o nome do cliente, a descrição do serviço e o nome do profissional responsável.

# Relatório de Implementação das Funcionalidades

## I. Manter o cadastro de clientes e profissionais

**Objetivo:** Permitir que os usuários adicionem uma foto ao realizar o cadastro de clientes e profissionais.

### Alterações realizadas

- **Cadastro de clientes:**
  - Alterações feitas: Adicionamos o atributo `foto` nas chamadas da classe `Cliente` e utilizamos o componente `st.file_uploader` para permitir que o usuário selecione uma imagem durante o cadastro. Também utilizamos o parâmetro `type` para restringir os arquivos selecionados aos formatos de imagem permitidos. Após alguns erros, adicionamos uma verificação antes de chamar as funções de inserir e atualizar do `Service`: `foto = foto.name if foto else None`. Essa verificação testa se existe uma foto selecionada. Caso exista, atribui o nome do arquivo à variável `foto`; caso contrário, atribui `None`, evitando erros ao enviar o valor para o banco de dados.Também adicionamos `from dao_sql.database import Database`, `Database.abrir()` e `Database.criar_tabelas()`. Essas instruções importam a classe responsável pelo banco de dados, abrem a conexão e criam as tabelas necessárias, caso ainda não existam.
  - Arquivos modificados: clientedao.py, cliente.py, manterclienteui.py, perfilclienteui.py, database.py, index.py e service.py

- **Cadastro de profissionais:**
  - Alterações feitas: adicionamos o atributo 'foto' nas chamadas da classe 'Cliente' e utilizamos o componente 'st.file_uploader' para permitir que o usuário selecione uma imagem durante o cadastro. Também utilizamos o parâmetro 'type' para restringir os arquivos selecionados aos formatos de imagem permitidos.
  - Arquivos modificados: profissionaldao.py, profissional.py, manterprofissionalui.py, perfilprofissionalui.py e database.py

### Resultado

Após as alterações, o cadastro de clientes e profissionais passou a permitir o envio de uma foto durante o preenchimento do formulário. A imagem selecionada é armazenada junto às informações do usuário, ficando associada ao seu cadastro no sistema.

---

## II. Visualizar perfil

**Objetivo:** Permitir que os usuários visualizem e alterem a foto do próprio perfil.

### Alterações realizadas
- [Descreva como a foto passou a ser exibida.]
- [Explique como funciona a alteração da foto.]
- [Informe quais arquivos foram modificados.]

### Resultado
[Descreva o funcionamento final da visualização e alteração da foto.]

---

## III. Totalizar atendimentos dos profissionais

**Objetivo:** Exibir uma tabela e um gráfico com a quantidade de atendimentos realizados por cada profissional em um intervalo de tempo informado pelo usuário.

### Alterações realizadas
- [Descreva como foi feita a seleção da data inicial e final.]
- [Explique como os atendimentos são filtrados pelo período.]
- [Descreva como os dados são agrupados por profissional.]
- [Explique como a tabela é exibida.]
- [Explique como o gráfico é gerado.]
- [Informe quais arquivos foram modificados.]

### Resultado
[Descreva o resultado apresentado na tela.]

---

## IV. Totalizar meus atendimentos

**Objetivo:** Exibir uma tabela e um gráfico com a quantidade de vezes que cada tipo de serviço foi realizado pelo profissional em um intervalo de tempo.

### Alterações realizadas
- [Descreva como o profissional informa o período desejado.]
- [Explique como os atendimentos são filtrados.]
- [Descreva como os serviços são agrupados e contabilizados.]
- [Explique como a tabela é exibida.]
- [Explique como o gráfico é gerado.]
- [Informe quais arquivos foram modificados.]

### Resultado
[Descreva o resultado apresentado na tela.]

---

## V. Mostrar agenda da semana

**Objetivo:** Permitir que o administrador visualize todos os horários agendados nos próximos sete dias, incluindo o dia atual.

### Alterações realizadas
- [Explique como foi feita a busca dos horários.]
- [Descreva como foi aplicado o filtro dos próximos sete dias.]
- [Informe como são selecionados apenas os horários agendados.]
- [Descreva as informações exibidas: ID, data e hora, cliente, serviço e profissional.]
- [Explique como os horários são ordenados.]
- [Informe quais arquivos foram modificados.]

### Resultado
[Descreva como a agenda semanal é apresentada ao administrador.]

---

## VI. Nova funcionalidade — Listar serviços agendados

**Objetivo:** Implementar uma funcionalidade que permita [descreva o objetivo da funcionalidade].

### Alterações realizadas
- [Descreva como a funcionalidade foi implementada.]
- [Explique quais informações são exibidas.]
- [Descreva como o usuário acessa essa funcionalidade.]
- [Informe quais arquivos foram criados ou modificados.]

### Resultado
[Descreva o funcionamento final da nova funcionalidade.]

---

## Conclusão

[Faça um breve resumo das melhorias realizadas no sistema e explique como elas contribuíram para seu funcionamento.]

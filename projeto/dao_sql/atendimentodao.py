from dao_sql.dao import DAO
from models.atendimento import Atendimento
from datetime import datetime 

class AtendimentoDAO(DAO):
    @classmethod
    def inserir(cls, obj):
        cls.abrir()
        sql = """
            INSERT INTO atendimento (data, queixa_principal, historico_saude, avaliacao, prescricao, id_horario)
            VALUES (?, ?, ?, ?, ?, ?)
        """
        cls.execute(sql, (obj.get_data().strftime("%d/%m/%Y %H:%M"), obj.get_queixa_principal(), obj.get_historico_saude(), obj.get_avaliacao(), obj.get_prescricao(), obj.get_id_horario()))
        cls.fechar()


    @classmethod
    def listar(cls):
        cls.abrir()
        sql = "SELECT * FROM atendimento"
        cursor = cls.execute(sql)
        rows = cursor.fetchall()
        objs = []
        for (id, data, queixa_principal, historico_saude, avaliacao, prescricao, id_horario) in rows:
                    
            data = datetime.strptime(data, "%d/%m/%Y %H:%M")
            obj = Atendimento(id, data, queixa_principal, historico_saude, avaliacao, prescricao, id_horario)
            obj.set_id_horario(id_horario)
            objs.append(obj)
        cls.fechar()
        return objs

    @classmethod
    def listar_id(cls, id):
        cls.abrir()
        sql = "SELECT * FROM atendimento WHERE id = ?"
        cursor = cls.execute(sql, (id,))
        row = cursor.fetchone()
        obj = Atendimento(*row) if row else None
        cls.fechar()
        return obj

    @classmethod
    def atualizar(cls, obj):
        cls.abrir()
        sql = """
            UPDATE atendimento SET data=?, queixa_principal=?, historico_saude=?, avaliacao=?, prescricao=?, id_horario=?
            WHERE id=?
        """
        cls.execute(sql, (obj.get_data().strftime("%d/%m/%Y %H:%M"), obj.get_queixa_principal(), obj.get_historico_saude(), obj.get_avaliacao(), obj.get_prescricao(), obj.get_id_horario(), obj.get_id()))
        cls.fechar()

    @classmethod
    def excluir(cls, id):
        cls.abrir()
        sql = "DELETE FROM atendimento WHERE id=?"
        cls.execute(sql, (id,))
        cls.fechar()
        
    @classmethod
    def totalizar_atendimentos(cls):
            cls.abrir()
            
            sql = """
                SELECT profissional.nome, COUNT(atendimento.id) FROM atendimento 
                INNER JOIN horario ON atendimento.id_horario = horario.id
                INNER JOIN profissional ON horario.id_profissional = profissional.id
                GROUP BY profissional.id, profissional.nome 
            """
            
            cursor = cls.execute(sql)
            rows = cursor.fetchall()
            objs = []
            for nome, total in rows:
               objs.append((nome, total))
            cls.fechar()
            return objs
    
    @classmethod
    def totalizar_meusatendimentos(cls):
            cls.abrir()
            
            sql = """
                SELECT servico.descricao, COUNT(atendimento.id) FROM atendimento 
                INNER JOIN horario ON atendimento.id_horario = horario.id
                INNER JOIN servico ON horario.id_servico = servico.id
                GROUP BY servico.id, servico.descricao 
            """
            
            cursor = cls.execute(sql)
            rows = cursor.fetchall()
            objs = []
            for descricao, total in rows:
               objs.append((descricao, total))
            cls.fechar()
            return objs
    
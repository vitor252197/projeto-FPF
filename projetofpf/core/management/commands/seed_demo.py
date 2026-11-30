from django.core.management.base import BaseCommand
from core.models import Maquina, MotivoParada, Turno

class Command(BaseCommand):
    help = "Cria dados iniciais do Painel OEE"
    def handle(self, *args, **kwargs):
        turnos = [("Turno A", "06:00", "14:00"), ("Turno B", "14:00", "22:00"), ("Turno C", "22:00", "06:00")]
        turno_map = {}
        for nome, inicio, fim in turnos:
            t, _ = Turno.objects.get_or_create(nome=nome, defaults={"inicio": inicio, "fim": fim})
            turno_map[nome] = t
        for descricao, categoria in [("Falha mecânica", "Manutenção"), ("Ajuste de ferramenta", "Manutenção"), ("Falta de material", "Produção"), ("Troca de produto", "Produção"), ("Inspeção de qualidade", "Qualidade"), ("Limpeza da máquina", "Operacional")]:
            MotivoParada.objects.get_or_create(descricao=descricao, defaults={"categoria": categoria})
        machines = [("Torno CNC 01", "TC-01", "Usinagem", "Turno A"), ("Prensa Hidráulica 02", "PH-02", "Estamparia", "Turno B"), ("Injetora 03", "IN-03", "Injeção", "Turno C"), ("Linha de Montagem 04", "LM-04", "Montagem", "Turno A")]
        for nome, codigo, setor, turno in machines:
            Maquina.objects.get_or_create(codigo=codigo, defaults={"nome": nome, "setor": setor, "turno": turno_map[turno]})
        self.stdout.write(self.style.SUCCESS("Dados iniciais criados."))

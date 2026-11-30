from django.core.validators import MinValueValidator
from django.db import models

class Turno(models.Model):
    nome = models.CharField(max_length=80, unique=True)
    inicio = models.TimeField()
    fim = models.TimeField()
    ativo = models.BooleanField(default=True)
    class Meta:
        ordering = ["inicio"]
    def __str__(self):
        return f"{self.nome} ({self.inicio:%H:%M}–{self.fim:%H:%M})"

class Maquina(models.Model):
    nome = models.CharField(max_length=120)
    codigo = models.CharField(max_length=40, unique=True)
    setor = models.CharField(max_length=100)
    turno = models.ForeignKey(Turno, on_delete=models.PROTECT, related_name="maquinas")
    imagem = models.ImageField(upload_to="maquinas/", blank=True, null=True)
    ativo = models.BooleanField(default=True)
    criada_em = models.DateTimeField(auto_now_add=True)
    class Meta:
        ordering = ["nome"]
    def __str__(self):
        return f"{self.nome} · {self.codigo}"

class MotivoParada(models.Model):
    CATEGORIAS = [("Manutenção", "Manutenção"), ("Produção", "Produção"), ("Operacional", "Operacional"), ("Qualidade", "Qualidade"), ("Atípica", "Atípica")]
    descricao = models.CharField(max_length=120, unique=True)
    categoria = models.CharField(max_length=30, choices=CATEGORIAS, default="Manutenção")
    ativo = models.BooleanField(default=True)
    def __str__(self):
        return self.descricao

class ApontamentoParada(models.Model):
    STATUS = [("FINALIZADA", "Finalizada"), ("ABERTA", "Aberta"), ("CANCELADA", "Cancelada")]
    maquina = models.ForeignKey(Maquina, on_delete=models.PROTECT, related_name="paradas")
    turno = models.ForeignKey(Turno, on_delete=models.PROTECT, related_name="paradas")
    motivo = models.ForeignKey(MotivoParada, on_delete=models.PROTECT, related_name="apontamentos")
    inicio = models.DateTimeField()
    fim = models.DateTimeField(blank=True, null=True)
    duracao_minutos = models.PositiveIntegerField(validators=[MinValueValidator(1)])
    observacao = models.TextField(blank=True)
    status = models.CharField(max_length=20, choices=STATUS, default="FINALIZADA")
    criada_em = models.DateTimeField(auto_now_add=True)
    class Meta:
        ordering = ["-inicio"]
    def __str__(self):
        return f"{self.maquina} · {self.motivo} · {self.inicio:%d/%m %H:%M}"

class ParadaAtipica(models.Model):
    maquina = models.ForeignKey(Maquina, on_delete=models.PROTECT, related_name="paradas_atipicas")
    turno = models.ForeignKey(Turno, on_delete=models.PROTECT, related_name="paradas_atipicas")
    descricao = models.CharField(max_length=180)
    detalhes = models.TextField(blank=True)
    inicio = models.DateTimeField()
    duracao_minutos = models.PositiveIntegerField(validators=[MinValueValidator(1)])
    foto = models.ImageField(upload_to="paradas_atipicas/", blank=True, null=True)
    criada_em = models.DateTimeField(auto_now_add=True)
    class Meta:
        ordering = ["-inicio"]
    def __str__(self):
        return f"Atípica · {self.maquina} · {self.descricao}"

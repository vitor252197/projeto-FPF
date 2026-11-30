from django import forms
from .models import ApontamentoParada, Maquina, ParadaAtipica

class ApontamentoForm(forms.ModelForm):
    class Meta:
        model = ApontamentoParada
        fields = ["turno", "maquina", "motivo", "inicio", "duracao_minutos", "observacao"]
        widgets = {"inicio": forms.DateTimeInput(attrs={"type": "datetime-local"}), "observacao": forms.Textarea(attrs={"rows": 3, "placeholder": "Detalhes adicionais da parada..."})}
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["turno"].queryset = self.fields["turno"].queryset.filter(ativo=True)
        self.fields["maquina"].queryset = Maquina.objects.filter(ativo=True).select_related("turno")

class MaquinaForm(forms.ModelForm):
    class Meta:
        model = Maquina
        fields = ["nome", "codigo", "setor", "turno", "imagem", "ativo"]
        widgets = {"imagem": forms.ClearableFileInput(attrs={"accept": "image/*", "capture": "environment"})}

class ParadaAtipicaForm(forms.ModelForm):
    class Meta:
        model = ParadaAtipica
        fields = ["turno", "maquina", "descricao", "detalhes", "inicio", "duracao_minutos", "foto"]
        widgets = {"inicio": forms.DateTimeInput(attrs={"type": "datetime-local"}), "detalhes": forms.Textarea(attrs={"rows": 3}), "foto": forms.ClearableFileInput(attrs={"accept": "image/*", "capture": "environment"})}
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["maquina"].queryset = Maquina.objects.filter(ativo=True)
        self.fields["turno"].queryset = self.fields["turno"].queryset.filter(ativo=True)

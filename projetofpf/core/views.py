from datetime import timedelta
from django.contrib import messages
from django.db.models import Count, Sum
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from .forms import ApontamentoForm, MaquinaForm, ParadaAtipicaForm
from .models import ApontamentoParada, Maquina, MotivoParada, ParadaAtipica, Turno

def dashboard(request):
    form = ApontamentoForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        obj = form.save(commit=False)
        obj.fim = obj.inicio + timedelta(minutes=obj.duracao_minutos)
        obj.status = "FINALIZADA"
        obj.save()
        messages.success(request, "Parada registrada com sucesso.")
        return redirect("dashboard")
    hoje = timezone.localdate()
    paradas = ApontamentoParada.objects.select_related("maquina", "turno", "motivo").all()[:100]
    total = ApontamentoParada.objects.filter(inicio__date=hoje).count()
    minutos = ApontamentoParada.objects.filter(inicio__date=hoje).aggregate(total=Sum("duracao_minutos"))["total"] or 0
    stats = list(ApontamentoParada.objects.values("maquina__nome").annotate(total=Count("id"), minutos=Sum("duracao_minutos")).order_by("-total"))
    motivos = list(ApontamentoParada.objects.values("maquina__nome", "motivo__descricao").annotate(total=Count("id")).order_by("maquina__nome", "-total"))
    top_por_maquina = {}
    for item in motivos:
        top_por_maquina.setdefault(item["maquina__nome"], item)
    return render(request, "core/dashboard.html", {"form": form, "turnos": Turno.objects.filter(ativo=True), "maquinas": Maquina.objects.filter(ativo=True).select_related("turno"), "motivos": MotivoParada.objects.filter(ativo=True), "paradas": paradas, "total": total, "minutos": minutos, "stats": stats, "top_por_maquina": top_por_maquina.values(), "atipicas": ParadaAtipica.objects.select_related("maquina", "turno")[:20]})

def machine_create(request):
    form = MaquinaForm(request.POST or None, request.FILES or None)
    if request.method == "POST" and form.is_valid():
        form.save(); messages.success(request, "Máquina adicionada ao cadastro."); return redirect("dashboard")
    return render(request, "core/form_page.html", {"form": form, "title": "Adicionar nova máquina", "eyebrow": "CADASTRO", "submit": "Salvar máquina"})

def atypical_create(request):
    form = ParadaAtipicaForm(request.POST or None, request.FILES or None)
    if request.method == "POST" and form.is_valid():
        form.save(); messages.success(request, "Parada atípica salva no banco."); return redirect("dashboard")
    return render(request, "core/form_page.html", {"form": form, "title": "Registrar parada atípica", "eyebrow": "OCORRÊNCIA ANORMAL", "submit": "Salvar parada atípica"})

def history(request):
    qs = ApontamentoParada.objects.select_related("maquina", "turno", "motivo")
    if request.GET.get("maquina"): qs = qs.filter(maquina_id=request.GET["maquina"])
    if request.GET.get("turno"): qs = qs.filter(turno_id=request.GET["turno"])
    if request.GET.get("status"): qs = qs.filter(status=request.GET["status"])
    return render(request, "core/history.html", {"paradas": qs[:300], "maquinas": Maquina.objects.filter(ativo=True), "turnos": Turno.objects.filter(ativo=True)})

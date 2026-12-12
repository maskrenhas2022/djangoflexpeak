from django.shortcuts import render, redirect, get_object_or_404
from .models import Homenagem


def inicio(request):
    if request.method == 'POST':
        nome_homenageado = request.POST.get('nome_homenageado', '').strip()
        titulo = request.POST.get('titulo', '').strip()
        categoria = request.POST.get('categoria', 'T')
        mensagem = request.POST.get('mensagem', '').strip()
        destaque = request.POST.get('destaque') == 'on'

        if nome_homenageado and titulo and mensagem:
            Homenagem.objects.create(
                nome_homenageado=nome_homenageado,
                titulo=titulo,
                categoria=categoria,
                mensagem=mensagem,
                destaque=destaque,
            )
        return redirect('inicio')

    homenagens = Homenagem.objects.all()
    total = homenagens.count()
    destaques = homenagens.filter(destaque=True).count()
    tributos = homenagens.filter(categoria='T').count()

    contexto = {
        'homenagens': homenagens,
        'total': total,
        'destaques': destaques,
        'tributos': tributos,
    }
    return render(request, 'tarefas/inicio.html', contexto)


def editar_homenagem(request, homenagem_id):
    homenagem = get_object_or_404(Homenagem, id=homenagem_id)

    if request.method == 'POST':
        nome_homenageado = request.POST.get('nome_homenageado', '').strip()
        titulo = request.POST.get('titulo', '').strip()
        categoria = request.POST.get('categoria', 'T')
        mensagem = request.POST.get('mensagem', '').strip()
        destaque = request.POST.get('destaque') == 'on'

        if nome_homenageado and titulo and mensagem:
            homenagem.nome_homenageado = nome_homenageado
            homenagem.titulo = titulo
            homenagem.categoria = categoria
            homenagem.mensagem = mensagem
            homenagem.destaque = destaque
            homenagem.save()
            return redirect('inicio')

    return render(request, 'tarefas/editar.html', {'homenagem': homenagem})


def alternar_destaque(request, homenagem_id):
    homenagem = get_object_or_404(Homenagem, id=homenagem_id)
    homenagem.destaque = not homenagem.destaque
    homenagem.save()
    return redirect('inicio')


def excluir_homenagem(request, homenagem_id):
    homenagem = get_object_or_404(Homenagem, id=homenagem_id)
    homenagem.delete()
    return redirect('inicio')
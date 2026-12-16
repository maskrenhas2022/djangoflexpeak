import contextlib
import io
from django.shortcuts import get_object_or_404, redirect, render
from .models import LicaoPython, TentativaCodigo


def _verificar_indentacao(codigo):
    """Informa em texto claro espaços/tabs no início de cada linha para leitores de tela."""
    avisos = []
    for numero_linha, linha in enumerate(codigo.splitlines(), start=1):
        if '\t' in linha:
            avisos.append(f"Linha {numero_linha} contém tabulação; prefira 4 espaços.")
        espacos = len(linha) - len(linha.lstrip(' '))
        if linha.strip() and espacos > 0 and espacos % 4 != 0:
            avisos.append(
                f"Linha {numero_linha} tem {espacos} espaços no início; o padrão recomendado é múltiplo de 4."
            )
    return avisos


def _executar_codigo_aluno(codigo, saida_esperada):
    """Executa código Python simples de estudo e retorna (aprovado, saida, feedback)."""
    avisos_indentacao = _verificar_indentacao(codigo)
    buffer = io.StringIO()
    ambiente_seguro = {
        '__builtins__': {
            'print': print,
            'range': range,
            'len': len,
            'int': int,
            'float': float,
            'str': str,
            'bool': bool,
            'list': list,
            'dict': dict,
            'sum': sum,
            'min': min,
            'max': max,
            'abs': abs,
            'round': round,
        }
    }

    try:
        with contextlib.redirect_stdout(buffer):
            exec(codigo, ambiente_seguro, {})
        saida = buffer.getvalue().strip()
        esperado = (saida_esperada or '').strip()

        if esperado:
            if saida == esperado:
                aprovado = True
                feedback = (
                    f"Resultado correto. A saída produzida foi exatamente: {saida}."
                )
            else:
                aprovado = False
                feedback = (
                    f"Ainda não bateu com o esperado. A saída esperada era '{esperado}', "
                    f"mas o código gerou '{saida or 'nenhuma saída'}'."
                )
        else:
            aprovado = True
            feedback = (
                f"Código executado sem erros. Saída obtida: {saida or 'nenhuma saída'}."
            )

        if avisos_indentacao:
            feedback += " Observação de indentação: " + " ".join(avisos_indentacao)

        return aprovado, saida, feedback

    except Exception as erro:
        feedback = f"Erro durante a execução do código Python: {erro}."
        if avisos_indentacao:
            feedback += " Observação de indentação: " + " ".join(avisos_indentacao)
        return False, "", feedback


def inicio(request):
    if request.method == 'POST':
        modulo = request.POST.get('modulo', 'Fundamentos de Python').strip() or 'Fundamentos de Python'
        titulo = request.POST.get('titulo', '').strip()
        nivel = request.POST.get('nivel', 'I')
        explicacao = request.POST.get('explicacao', '').strip()
        orientacao_professor = request.POST.get('orientacao_professor', '').strip()
        codigo_inicial = request.POST.get('codigo_inicial', "print('Olá, Flex Peak!')\n")
        saida_esperada = request.POST.get('saida_esperada', '').strip()
        dica_acessibilidade = request.POST.get('dica_acessibilidade', '').strip()
        em_destaque = request.POST.get('em_destaque') == 'on'

        if titulo and explicacao:
            LicaoPython.objects.create(
                modulo=modulo,
                titulo=titulo,
                nivel=nivel,
                explicacao=explicacao,
                orientacao_professor=orientacao_professor,
                codigo_inicial=codigo_inicial,
                saida_esperada=saida_esperada,
                dica_acessibilidade=dica_acessibilidade,
                em_destaque=em_destaque,
            )
        return redirect('inicio')

    licoes = LicaoPython.objects.all()
    contexto = {
        'licoes': licoes,
        'total': licoes.count(),
        'destaques': licoes.filter(em_destaque=True).count(),
        'iniciantes': licoes.filter(nivel='I').count(),
    }
    return render(request, 'tarefas/inicio.html', contexto)


def praticar_licao(request, licao_id):
    licao = get_object_or_404(LicaoPython, id=licao_id)
    codigo = licao.codigo_inicial
    saida = ''
    feedback = ''
    aprovado = None

    if request.method == 'POST':
        codigo = request.POST.get('codigo', '')
        aprovado, saida, feedback = _executar_codigo_aluno(codigo, licao.saida_esperada)
        TentativaCodigo.objects.create(
            licao=licao,
            codigo_enviado=codigo,
            saida_obtida=saida,
            feedback_acessivel=feedback,
            aprovado=aprovado,
        )

    ultimas_tentativas = licao.tentativas.all()[:5]
    return render(
        request,
        'tarefas/praticar.html',
        {
            'licao': licao,
            'codigo': codigo,
            'saida': saida,
            'feedback': feedback,
            'aprovado': aprovado,
            'ultimas_tentativas': ultimas_tentativas,
        },
    )


def editar_licao(request, licao_id):
    licao = get_object_or_404(LicaoPython, id=licao_id)

    if request.method == 'POST':
        modulo = request.POST.get('modulo', 'Fundamentos de Python').strip() or 'Fundamentos de Python'
        titulo = request.POST.get('titulo', '').strip()
        nivel = request.POST.get('nivel', 'I')
        explicacao = request.POST.get('explicacao', '').strip()
        orientacao_professor = request.POST.get('orientacao_professor', '').strip()
        codigo_inicial = request.POST.get('codigo_inicial', '')
        saida_esperada = request.POST.get('saida_esperada', '').strip()
        dica_acessibilidade = request.POST.get('dica_acessibilidade', '').strip()
        em_destaque = request.POST.get('em_destaque') == 'on'

        if titulo and explicacao:
            licao.modulo = modulo
            licao.titulo = titulo
            licao.nivel = nivel
            licao.explicacao = explicacao
            licao.orientacao_professor = orientacao_professor
            licao.codigo_inicial = codigo_inicial
            licao.saida_esperada = saida_esperada
            licao.dica_acessibilidade = dica_acessibilidade
            licao.em_destaque = em_destaque
            licao.save()
            return redirect('inicio')

    return render(request, 'tarefas/editar.html', {'licao': licao})


def alternar_destaque(request, licao_id):
    licao = get_object_or_404(LicaoPython, id=licao_id)
    licao.em_destaque = not licao.em_destaque
    licao.save()
    return redirect('inicio')


def excluir_licao(request, licao_id):
    licao = get_object_or_404(LicaoPython, id=licao_id)
    licao.delete()
    return redirect('inicio')
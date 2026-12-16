from django.db import models


class LicaoPython(models.Model):
    NIVEL_CHOICES = [
        ('I', 'Iniciante'),
        ('B', 'Básico'),
        ('P', 'Prática Guiada'),
    ]

    modulo = models.CharField(max_length=120, default='Fundamentos de Python')
    titulo = models.CharField(max_length=180)
    nivel = models.CharField(max_length=1, choices=NIVEL_CHOICES, default='I')
    explicacao = models.TextField()
    orientacao_professor = models.TextField(blank=True)
    codigo_inicial = models.TextField(default="print('Olá, Flex Peak!')\n")
    saida_esperada = models.TextField(blank=True)
    dica_acessibilidade = models.TextField(blank=True)
    em_destaque = models.BooleanField(default=False)
    criada_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-em_destaque', 'id']

    def __str__(self):
        return f"{self.titulo} ({self.get_nivel_display()})"


class TentativaCodigo(models.Model):
    licao = models.ForeignKey(
        LicaoPython,
        on_delete=models.CASCADE,
        related_name='tentativas',
    )
    codigo_enviado = models.TextField()
    saida_obtida = models.TextField(blank=True)
    feedback_acessivel = models.TextField()
    aprovado = models.BooleanField(default=False)
    enviada_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-enviada_em']

    def __str__(self):
        status = "Aprovado" if self.aprovado else "Revisar"
        return f"{self.licao.titulo} — {status}"
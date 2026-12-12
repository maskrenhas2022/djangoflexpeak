from django.db import models


class Homenagem(models.Model):
    CATEGORIA_CHOICES = [
        ('T', 'Tributo'),
        ('M', 'Marco / Conquista'),
        ('D', 'Despedida / Gratidão'),
        ('C', 'Comemoração'),
    ]

    nome_homenageado = models.CharField(max_length=150)
    titulo = models.CharField(max_length=180)
    categoria = models.CharField(max_length=1, choices=CATEGORIA_CHOICES, default='T')
    mensagem = models.TextField()
    destaque = models.BooleanField(default=False)
    criada_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-destaque', '-criada_em']

    def __str__(self):
        return f"{self.titulo} — {self.nome_homenageado}"
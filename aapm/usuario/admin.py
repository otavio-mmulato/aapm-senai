from django.contrib import admin

from .models import Modalidade, Aluno, Galeria

class UsuarioAdmin(admin.ModelAdmin):
    list_display = ('nome', 'turma', 'telefone', 'email', 'modalidade', 'socio', 'faz_parte_do_time', 'nome_do_time')


admin.site.register(Modalidade)
admin.site.register(Aluno, UsuarioAdmin)
admin.site.register(Galeria)
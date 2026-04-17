from django.shortcuts import render
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import TemplateView

# 1. Página Pública (Qualquer um vê)
def home_publica(request):
    return render(request, 'funcionarios/home.html')

# 2. Painel Geral (Protegido - Só logado vê)
class PainelFuncionarioView(LoginRequiredMixin, TemplateView):
    template_name = 'funcionarios/painel.html'
    login_url = '/login/' # Redireciona para login se tentar invadir

# 3. Perfil do Funcionário (Protegido e usa o request.user)
class PerfilFuncionarioView(LoginRequiredMixin, TemplateView):
    template_name = 'funcionarios/perfil.html'
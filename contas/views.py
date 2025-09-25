from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages

def registro(request):
    """Página para criar nova conta"""
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)  # Faz login automático após criar conta
            messages.success(request, 'Conta criada com sucesso!')
            return redirect('produtos:lista')
    else:
        form = UserCreationForm()
    
    context = {
        'form': form,
    }
    
    return render(request, 'registration/registro.html', context)
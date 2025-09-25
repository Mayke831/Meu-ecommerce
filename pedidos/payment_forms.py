from django import forms
from .models import Pagamento
from datetime import date, timedelta

class PagamentoForm(forms.Form):
    metodo = forms.ChoiceField(
        choices=Pagamento.METODO_PAGAMENTO_CHOICES,
        widget=forms.RadioSelect(attrs={'class': 'form-check-input'}),
        label="Método de Pagamento"
    )

class PagamentoPIXForm(forms.Form):
    confirmar_pagamento = forms.BooleanField(
        required=True,
        widget=forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        label="Confirmo que realizei o pagamento via PIX"
    )

class PagamentoCartaoForm(forms.Form):
    nome_portador = forms.CharField(
        max_length=100,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Nome como impresso no cartão'
        }),
        label="Nome do Portador"
    )
    numero_cartao = forms.CharField(
        max_length=19,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': '1234 5678 9012 3456',
            'data-mask': '0000 0000 0000 0000'
        }),
        label="Número do Cartão"
    )
    validade = forms.CharField(
        max_length=5,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'MM/AA',
            'data-mask': '00/00'
        }),
        label="Validade"
    )
    cvv = forms.CharField(
        max_length=4,
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': '123'
        }),
        label="CVV"
    )
    
    def clean_numero_cartao(self):
        numero = self.cleaned_data['numero_cartao'].replace(' ', '')
        if len(numero) != 16 or not numero.isdigit():
            raise forms.ValidationError("Número do cartão deve ter 16 dígitos")
        return numero
    
    def clean_cvv(self):
        cvv = self.cleaned_data['cvv']
        if len(cvv) not in [3, 4] or not cvv.isdigit():
            raise forms.ValidationError("CVV deve ter 3 ou 4 dígitos")
        return cvv

class PagamentoBoletoForm(forms.Form):
    confirmar_dados = forms.BooleanField(
        required=True,
        widget=forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        label="Confirmo que os dados estão corretos para emissão do boleto"
    )
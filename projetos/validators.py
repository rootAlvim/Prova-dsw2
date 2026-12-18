from django.core.exceptions import ValidationError



def validar_minimo_palavras(value):
    palavras = value.split()
    if len(palavras) < 20:
        raise ValidationError("O resumo deve ter pelomenos 20 palavras.(foram informadas %(value)s)",params={"value": len(palavras)},)


def validar_tamanho_arquivo(value):
    tamanho_maximo = 10 * 1024 * 1024  
    if value.size > tamanho_maximo:
        raise ValidationError("O arquivo não pode ser maior que 10MB.")
from inspect import signature as _mutmut_signature
from typing import Annotated
from typing import Callable
from typing import ClassVar


MutantDict = Annotated[dict[str, Callable], "Mutant"]


def _mutmut_trampoline(orig, mutants, call_args, call_kwargs, self_arg = None):
    """Forward call to original or mutated function, depending on the environment"""
    import os
    mutant_under_test = os.environ['MUTANT_UNDER_TEST']
    if mutant_under_test == 'fail':
        from mutmut.__main__ import MutmutProgrammaticFailException
        raise MutmutProgrammaticFailException('Failed programmatically')      
    elif mutant_under_test == 'stats':
        from mutmut.__main__ import record_trampoline_hit
        record_trampoline_hit(orig.__module__ + '.' + orig.__name__)
        result = orig(*call_args, **call_kwargs)
        return result
    prefix = orig.__module__ + '.' + orig.__name__ + '__mutmut_'
    if not mutant_under_test.startswith(prefix):
        result = orig(*call_args, **call_kwargs)
        return result
    mutant_name = mutant_under_test.rpartition('.')[-1]
    if self_arg:
        # call to a class method where self is not bound
        result = mutants[mutant_name](self_arg, *call_args, **call_kwargs)
    else:
        result = mutants[mutant_name](*call_args, **call_kwargs)
    return result
def x_calcular_desconto_c0__mutmut_orig(preco):
    """Aplica um desconto de 10% para preços acima de 100."""
    valor_final = preco
    if preco > 100:
        valor_final = preco * 0.90  # Aplica 10% de desconto
    return valor_final
def x_calcular_desconto_c0__mutmut_1(preco):
    """Aplica um desconto de 10% para preços acima de 100."""
    valor_final = None
    if preco > 100:
        valor_final = preco * 0.90  # Aplica 10% de desconto
    return valor_final
def x_calcular_desconto_c0__mutmut_2(preco):
    """Aplica um desconto de 10% para preços acima de 100."""
    valor_final = preco
    if preco >= 100:
        valor_final = preco * 0.90  # Aplica 10% de desconto
    return valor_final
def x_calcular_desconto_c0__mutmut_3(preco):
    """Aplica um desconto de 10% para preços acima de 100."""
    valor_final = preco
    if preco > 101:
        valor_final = preco * 0.90  # Aplica 10% de desconto
    return valor_final
def x_calcular_desconto_c0__mutmut_4(preco):
    """Aplica um desconto de 10% para preços acima de 100."""
    valor_final = preco
    if preco > 100:
        valor_final = None  # Aplica 10% de desconto
    return valor_final
def x_calcular_desconto_c0__mutmut_5(preco):
    """Aplica um desconto de 10% para preços acima de 100."""
    valor_final = preco
    if preco > 100:
        valor_final = preco / 0.90  # Aplica 10% de desconto
    return valor_final
def x_calcular_desconto_c0__mutmut_6(preco):
    """Aplica um desconto de 10% para preços acima de 100."""
    valor_final = preco
    if preco > 100:
        valor_final = preco * 1.9  # Aplica 10% de desconto
    return valor_final

x_calcular_desconto_c0__mutmut_mutants : ClassVar[MutantDict] = {
'x_calcular_desconto_c0__mutmut_1': x_calcular_desconto_c0__mutmut_1, 
    'x_calcular_desconto_c0__mutmut_2': x_calcular_desconto_c0__mutmut_2, 
    'x_calcular_desconto_c0__mutmut_3': x_calcular_desconto_c0__mutmut_3, 
    'x_calcular_desconto_c0__mutmut_4': x_calcular_desconto_c0__mutmut_4, 
    'x_calcular_desconto_c0__mutmut_5': x_calcular_desconto_c0__mutmut_5, 
    'x_calcular_desconto_c0__mutmut_6': x_calcular_desconto_c0__mutmut_6
}

def calcular_desconto_c0(*args, **kwargs):
    result = _mutmut_trampoline(x_calcular_desconto_c0__mutmut_orig, x_calcular_desconto_c0__mutmut_mutants, args, kwargs)
    return result 

calcular_desconto_c0.__signature__ = _mutmut_signature(x_calcular_desconto_c0__mutmut_orig)
x_calcular_desconto_c0__mutmut_orig.__name__ = 'x_calcular_desconto_c0'

def x_calcular_desconto_c1__mutmut_orig(preco):
    """Aplica um desconto de 10% para preços acima de 100."""
    valor_final = preco
    if preco > 100:  # <-- Ponto de decisão com 2 saídas (True e False)
        valor_final = preco * 0.90
    return valor_final

def x_calcular_desconto_c1__mutmut_1(preco):
    """Aplica um desconto de 10% para preços acima de 100."""
    valor_final = None
    if preco > 100:  # <-- Ponto de decisão com 2 saídas (True e False)
        valor_final = preco * 0.90
    return valor_final

def x_calcular_desconto_c1__mutmut_2(preco):
    """Aplica um desconto de 10% para preços acima de 100."""
    valor_final = preco
    if preco >= 100:  # <-- Ponto de decisão com 2 saídas (True e False)
        valor_final = preco * 0.90
    return valor_final

def x_calcular_desconto_c1__mutmut_3(preco):
    """Aplica um desconto de 10% para preços acima de 100."""
    valor_final = preco
    if preco > 101:  # <-- Ponto de decisão com 2 saídas (True e False)
        valor_final = preco * 0.90
    return valor_final

def x_calcular_desconto_c1__mutmut_4(preco):
    """Aplica um desconto de 10% para preços acima de 100."""
    valor_final = preco
    if preco > 100:  # <-- Ponto de decisão com 2 saídas (True e False)
        valor_final = None
    return valor_final

def x_calcular_desconto_c1__mutmut_5(preco):
    """Aplica um desconto de 10% para preços acima de 100."""
    valor_final = preco
    if preco > 100:  # <-- Ponto de decisão com 2 saídas (True e False)
        valor_final = preco / 0.90
    return valor_final

def x_calcular_desconto_c1__mutmut_6(preco):
    """Aplica um desconto de 10% para preços acima de 100."""
    valor_final = preco
    if preco > 100:  # <-- Ponto de decisão com 2 saídas (True e False)
        valor_final = preco * 1.9
    return valor_final

x_calcular_desconto_c1__mutmut_mutants : ClassVar[MutantDict] = {
'x_calcular_desconto_c1__mutmut_1': x_calcular_desconto_c1__mutmut_1, 
    'x_calcular_desconto_c1__mutmut_2': x_calcular_desconto_c1__mutmut_2, 
    'x_calcular_desconto_c1__mutmut_3': x_calcular_desconto_c1__mutmut_3, 
    'x_calcular_desconto_c1__mutmut_4': x_calcular_desconto_c1__mutmut_4, 
    'x_calcular_desconto_c1__mutmut_5': x_calcular_desconto_c1__mutmut_5, 
    'x_calcular_desconto_c1__mutmut_6': x_calcular_desconto_c1__mutmut_6
}

def calcular_desconto_c1(*args, **kwargs):
    result = _mutmut_trampoline(x_calcular_desconto_c1__mutmut_orig, x_calcular_desconto_c1__mutmut_mutants, args, kwargs)
    return result 

calcular_desconto_c1.__signature__ = _mutmut_signature(x_calcular_desconto_c1__mutmut_orig)
x_calcular_desconto_c1__mutmut_orig.__name__ = 'x_calcular_desconto_c1'
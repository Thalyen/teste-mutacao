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
def x_calcular_desconto_c2__mutmut_orig(preco, eh_vip):
    """Aplica 15% de desconto se o preço for > 500 E o cliente for VIP."""
    valor_final = preco
    if preco > 500 and eh_vip:
        valor_final = preco * 0.85
    return valor_final
def x_calcular_desconto_c2__mutmut_1(preco, eh_vip):
    """Aplica 15% de desconto se o preço for > 500 E o cliente for VIP."""
    valor_final = None
    if preco > 500 and eh_vip:
        valor_final = preco * 0.85
    return valor_final
def x_calcular_desconto_c2__mutmut_2(preco, eh_vip):
    """Aplica 15% de desconto se o preço for > 500 E o cliente for VIP."""
    valor_final = preco
    if preco > 500 or eh_vip:
        valor_final = preco * 0.85
    return valor_final
def x_calcular_desconto_c2__mutmut_3(preco, eh_vip):
    """Aplica 15% de desconto se o preço for > 500 E o cliente for VIP."""
    valor_final = preco
    if preco >= 500 and eh_vip:
        valor_final = preco * 0.85
    return valor_final
def x_calcular_desconto_c2__mutmut_4(preco, eh_vip):
    """Aplica 15% de desconto se o preço for > 500 E o cliente for VIP."""
    valor_final = preco
    if preco > 501 and eh_vip:
        valor_final = preco * 0.85
    return valor_final
def x_calcular_desconto_c2__mutmut_5(preco, eh_vip):
    """Aplica 15% de desconto se o preço for > 500 E o cliente for VIP."""
    valor_final = preco
    if preco > 500 and eh_vip:
        valor_final = None
    return valor_final
def x_calcular_desconto_c2__mutmut_6(preco, eh_vip):
    """Aplica 15% de desconto se o preço for > 500 E o cliente for VIP."""
    valor_final = preco
    if preco > 500 and eh_vip:
        valor_final = preco / 0.85
    return valor_final
def x_calcular_desconto_c2__mutmut_7(preco, eh_vip):
    """Aplica 15% de desconto se o preço for > 500 E o cliente for VIP."""
    valor_final = preco
    if preco > 500 and eh_vip:
        valor_final = preco * 1.85
    return valor_final

x_calcular_desconto_c2__mutmut_mutants : ClassVar[MutantDict] = {
'x_calcular_desconto_c2__mutmut_1': x_calcular_desconto_c2__mutmut_1, 
    'x_calcular_desconto_c2__mutmut_2': x_calcular_desconto_c2__mutmut_2, 
    'x_calcular_desconto_c2__mutmut_3': x_calcular_desconto_c2__mutmut_3, 
    'x_calcular_desconto_c2__mutmut_4': x_calcular_desconto_c2__mutmut_4, 
    'x_calcular_desconto_c2__mutmut_5': x_calcular_desconto_c2__mutmut_5, 
    'x_calcular_desconto_c2__mutmut_6': x_calcular_desconto_c2__mutmut_6, 
    'x_calcular_desconto_c2__mutmut_7': x_calcular_desconto_c2__mutmut_7
}

def calcular_desconto_c2(*args, **kwargs):
    result = _mutmut_trampoline(x_calcular_desconto_c2__mutmut_orig, x_calcular_desconto_c2__mutmut_mutants, args, kwargs)
    return result 

calcular_desconto_c2.__signature__ = _mutmut_signature(x_calcular_desconto_c2__mutmut_orig)
x_calcular_desconto_c2__mutmut_orig.__name__ = 'x_calcular_desconto_c2'
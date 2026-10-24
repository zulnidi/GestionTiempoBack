class RecursoNoEncontrado(ValueError):
    """El recurso pedido no existe (se traduce a HTTP 404).

    Hereda de ValueError para que el código que ya capturaba ValueError
    siga funcionando; el manejador de excepciones distingue ambos casos.
    """

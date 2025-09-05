def validateFields(habitacionId, clienteId, year, monthArrive, monthLeave, dayArrive, dayLeave):
    """
    Verifica que todos los campos obligatorios estén completos.
    
    Devuelve:
        True  -> si hay algún campo vacío o inválido
        False -> si todos los campos están completos
    """
    campos = [habitacionId, clienteId, year, monthArrive, monthLeave, dayArrive, dayLeave]
    # all() devuelve True si todos tienen valor, not all() será True si falta alguno
    return not all(campos)

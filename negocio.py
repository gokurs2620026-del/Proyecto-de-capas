from persistencia import cargar_usuarios, guardar_usuarios

def registrar_usuario(documento, nombre, apellidos, fecha, diagnostico, contraseña):
    usuarios = cargar_usuarios()

    if not all([documento, nombre, apellidos, fecha, diagnostico, contraseña]):
        return False, "Debe llenar todos los campos"

    if not documento.isdigit() or int(documento) < 0:
        return False, "El documento debe ser un número positivo"

    if documento in usuarios:
        return False, "Este documento ya está registrado"

    usuarios[documento] = {
        "nombre": nombre,
        "apellidos": apellidos,
        "fecha": fecha,
        "diagnostico": diagnostico,
        "contraseña": contraseña
    }

    guardar_usuarios(usuarios)
    return True, f"Usuario {nombre} {apellidos} registrado correctamente"


def iniciar_sesion(documento, contraseña):
    usuarios = cargar_usuarios()
    if documento in usuarios and usuarios[documento]["contraseña"] == contraseña:
        usuario = usuarios[documento]
        usuario["documento"] = documento
        return True, usuario
    return False, "Documento o contraseña incorrectos"


def actualizar_usuario(usuario):
    usuarios = cargar_usuarios()
    documento = usuario.get("documento")
    if documento and documento in usuarios:
        usuarios[documento].update(usuario)
        guardar_usuarios(usuarios)
        return True
    return False

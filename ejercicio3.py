
cuenta = {
    "usuario": "jpardo",
    "password": "12345",
    "rol": "admin"
}
if "email" in cuenta:
    print(f"El correo registrado es: {cuenta['email']}")
else:
    print("La cuenta no tiene correo registrado.")
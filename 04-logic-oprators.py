# and
age = 25
licensed = True
if age >= 18 and licensed:
    print("Puedes manejar")
else:
    print("no puedes manejar")
# or
is_student = False
membership = True

if is_student or membership:
    print("Obtiene precio especial")
# not
is_admin = False
if not is_admin:
    print("No es administrador")
# Short Circuiting
name = False
print(name and name.upper())

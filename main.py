from flask import Flask, render_template, request

app = Flask(__name__)


@app.route('/')
def index():
    return render_template('index.html')



@app.route('/ejercicio1')
def ejercicio1():
    return render_template('ejercicio1.html')



@app.route('/resultado1', methods=['POST'])
def resultado1():
    nombre = request.form['nombre']
    edad = int(request.form['edad'])
    cantidad = int(request.form['cantidad'])

    precio_tarros = 9000
    total_sin_descuento = precio_tarros * cantidad

    
    if 18 <= edad <= 30:
        total_con_descuento = total_sin_descuento * 0.85    
    elif edad > 30:
        total_con_descuento = total_sin_descuento * 0.75    
    else:
        total_con_descuento = total_sin_descuento

    return render_template(
        'resultado1.html',
        nombre=nombre,
        total_sin_descuento=total_sin_descuento,
        total_con_descuento=int(total_con_descuento)
    )



@app.route('/ejercicio2')
def ejercicio2():
    return render_template('ejercicio2.html')



@app.route('/resultado2', methods=['POST'])
def resultado2():
    usuario = request.form['usuario']
    password = request.form['password']

    # Usuarios registrados
    if usuario == "juan" and password == "admin":
        mensaje = "Bienvenido administrador juan"
    elif usuario == "pepe" and password == "user":
        mensaje = "Bienvenido usuario pepe"
    else:
        mensaje = "Usuario o contraseña incorrectos"

    return render_template('resultado2.html', mensaje=mensaje)



if __name__ == '__main__':
    app.run(debug=True)

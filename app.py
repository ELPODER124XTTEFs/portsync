from flask import Flask, render_template, request, redirect

app = Flask(__name__)

# LISTA DE TURNOS
turnos_guardados = []

# PAGINA PRINCIPAL
@app.route('/')
def inicio():
    return render_template('index.html')


# TURNOS
@app.route('/turnos', methods=['GET', 'POST'])
def turnos():

    if request.method == 'POST':

        conductor = request.form['conductor']
        placa = request.form['placa']
        carga = request.form['carga']
        fecha = request.form['fecha']

        nuevo_turno = {
            'conductor': conductor,
            'placa': placa,
            'carga': carga,
            'fecha': fecha,
            'estado': 'En Espera'
        }

        turnos_guardados.append(nuevo_turno)

        return redirect('/filas')

    return render_template('turnos.html')


# FILAS
@app.route('/filas')
def filas():

    return render_template(
        'filas.html',
        turnos=turnos_guardados
    )


# MAPA
@app.route('/mapa')
def mapa():
    return render_template('mapa.html')


# DASHBOARD KPI
@app.route('/dashboard')
def dashboard():

    total_camiones = len(turnos_guardados)

    camiones_espera = 0

    for turno in turnos_guardados:

        if turno['estado'] == 'En Espera':
            camiones_espera += 1

    # OCUPACION SIMULADA
    ocupacion = total_camiones * 10

    if ocupacion > 100:
        ocupacion = 100

    # TIEMPO PROMEDIO SIMULADO
    tiempo_promedio = total_camiones * 5

    return render_template(

        'dashboard.html',

        total_camiones=total_camiones,
        camiones_espera=camiones_espera,
        ocupacion=ocupacion,
        tiempo_promedio=tiempo_promedio

    )


if __name__ == '__main__':
    app.run(debug=True)
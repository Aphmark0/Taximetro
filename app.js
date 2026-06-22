let intervalo;

let tiempoTotal = 0;
let tiempoMovimiento = 0;
let tiempoDetenido = 0;

let estado = "detenido";
let iniciado = false;

// Tarifas
const tarifaMovimiento = 0.25;
const tarifaDetenido = 0.15;

// Actualizar pantalla
function actualizarPantalla() {

    document.getElementById("contador").innerText =
        tiempoTotal + " s";
}

// Iniciar viaje
function iniciar() {

    if (iniciado) {
        return;
    }

    iniciado = true;

    estado = "movimiento";

    intervalo = setInterval(() => {

        tiempoTotal++;

        if (estado === "movimiento") {

            tiempoMovimiento++;

        } else if (estado === "detenido") {

            tiempoDetenido++;
        }

        actualizarPantalla();

    }, 1000);
}

// Parar taxi
function parar() {

    if (!iniciado) {
        return;
    }

    estado = "detenido";
}

// Continuar viaje
function continuar() {

    if (!iniciado) {
        return;
    }

    estado = "movimiento";
}

// Terminar viaje
function terminar() {

    clearInterval(intervalo);

    let costoMovimiento =
        tiempoMovimiento * tarifaMovimiento;

    let costoDetenido =
        tiempoDetenido * tarifaDetenido;

    let total =
        costoMovimiento + costoDetenido;

    document.getElementById("resultado").innerHTML =
        `
        <p>Tiempo en movimiento: ${tiempoMovimiento} s</p>

        <p>Tiempo detenido: ${tiempoDetenido} s</p>

        <h2>Total: S/ ${total.toFixed(2)}</h2>
        `;
}
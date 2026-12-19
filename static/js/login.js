
// ========================================
// AGROGESTIÓN - FUNCIONES DEL LOGIN
// ========================================

document.addEventListener("DOMContentLoaded", () => {

    const btnRegistro = document.getElementById("btn-registro");
    const btnLogin = document.getElementById("btn-login");

    const formRegistro = document.getElementById("form-registro");
    const formLogin = document.getElementById("form-login");

    const titulo = document.getElementById("titulo-formulario");
    const descripcion = document.getElementById(
        "descripcion-formulario"
    );

    const textoPie = document.getElementById("texto-pie");
    const enlacePie = document.getElementById("enlace-pie");

    // Mostrar formulario de registro
    function mostrarRegistro() {

        formRegistro.classList.remove("oculto");
        formLogin.classList.add("oculto");

        btnRegistro.classList.add("activa");
        btnLogin.classList.remove("activa");

        titulo.textContent = "Crea tu cuenta";

        descripcion.textContent =
            "Comienza a gestionar tu finca hoy mismo";

        textoPie.textContent = "¿Ya tienes una cuenta?";
        enlacePie.textContent = "Iniciar sesión";
    }

    // Mostrar formulario de inicio de sesión
    function mostrarLogin() {

        formLogin.classList.remove("oculto");
        formRegistro.classList.add("oculto");

        btnLogin.classList.add("activa");
        btnRegistro.classList.remove("activa");

        titulo.textContent = "Bienvenido de nuevo";

        descripcion.textContent =
            "Ingresa para gestionar tu finca";

        textoPie.textContent = "¿No tienes una cuenta?";
        enlacePie.textContent = "Crear cuenta";
    }

    // Eventos de las pestañas
    btnRegistro.addEventListener("click", mostrarRegistro);
    btnLogin.addEventListener("click", mostrarLogin);

    // Enlace inferior
    enlacePie.addEventListener("click", () => {

        if (formRegistro.classList.contains("oculto")) {
            mostrarRegistro();
        } else {
            mostrarLogin();
        }

    });

    // Mostrar u ocultar contraseñas
    document.querySelectorAll(".ver-password").forEach(boton => {

        boton.addEventListener("click", () => {

            const campo = document.getElementById(
                boton.dataset.target
            );

            campo.type = campo.type === "password"
                ? "text"
                : "password";

        });

    });

    // Validación visual del registro
  

    

});

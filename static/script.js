async function enviarMensaje() {

    let mensaje =
    document.getElementById('mensaje').value;

    let respuesta =
    await fetch('/mensaje', {

        method: 'POST',

        headers: {
            'Content-Type': 'application/json'
        },

        body: JSON.stringify({
            mensaje: mensaje
        })
    });

    let datos = await respuesta.json();

    let chat =
    document.getElementById('chat');

    chat.innerHTML += `
    <p><strong>Tú:</strong> ${mensaje}</p>
    <p><strong>Bot:</strong> ${datos.respuesta}</p>
    `;
}
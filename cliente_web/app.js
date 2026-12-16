const API_BASE = "http://localhost:8000/api";
let authToken = null;

function mostrar(status, data) {
  document.getElementById("salida").textContent =
    `HTTP Status: ${status}\n\n` + JSON.stringify(data, null, 2);
}

function headersAuth() {
  const headers = { "Content-Type": "application/json" };
  if (authToken) {
    headers["Authorization"] = `Token ${authToken}`;
  }
  return headers;
}

async function login() {
  const username = document.getElementById("username").value;
  const password = document.getElementById("password").value;
  try {
    const res = await fetch(`${API_BASE}/token/`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ username, password }),
    });
    const data = await res.json();
    if (res.ok && data.token) {
      authToken = data.token;
      document.getElementById("estado-auth").innerHTML =
        `Estado: <strong>Autenticado como ${username}</strong>`;
      mostrar(res.status, { mensaje: "Token recibido correctamente (oculto por seguridad)" });
    } else {
      mostrar(res.status, data);
    }
  } catch (err) {
    mostrar("BLOQUEADO (CORS / Red)", { error: err.message });
  }
}

function logout() {
  authToken = null;
  document.getElementById("estado-auth").innerHTML = "Estado: <strong>Anónimo</strong>";
  mostrar("N/A", { mensaje: "Modo anónimo activado." });
}

async function listarProductos() {
  try {
    const res = await fetch(`${API_BASE}/productos/`, { headers: headersAuth() });
    const data = await res.json();
    mostrar(res.status, data);
  } catch (err) {
    mostrar("BLOQUEADO (CORS / Red)", { error: err.message });
  }
}

async function crearProducto() {
  const payload = {
    nombre: document.getElementById("nombre").value,
    categoria: document.getElementById("categoria").value,
    cantidad: parseInt(document.getElementById("cantidad").value, 10),
    precio: parseFloat(document.getElementById("precio").value),
  };
  try {
    const res = await fetch(`${API_BASE}/productos/`, {
      method: "POST",
      headers: headersAuth(),
      body: JSON.stringify(payload),
    });
    const data = await res.json();
    mostrar(res.status, data);
  } catch (err) {
    mostrar("BLOQUEADO (CORS / Red)", { error: err.message });
  }
}

async function enviarInvalido() {
  try {
    const res = await fetch(`${API_BASE}/productos/`, {
      method: "POST",
      headers: headersAuth(),
      body: JSON.stringify({ nombre: "", categoria: "", cantidad: -5, precio: -100 }),
    });
    const data = await res.json();
    mostrar(res.status, data);
  } catch (err) {
    mostrar("BLOQUEADO (CORS / Red)", { error: err.message });
  }
}

async function editarPorId() {
  const id = document.getElementById("id-objetivo").value;
  try {
    const res = await fetch(`${API_BASE}/productos/${id}/`, {
      method: "PATCH",
      headers: headersAuth(),
      body: JSON.stringify({ precio: 1 }),
    });
    const data = await res.json();
    mostrar(res.status, data);
  } catch (err) {
    mostrar("BLOQUEADO (CORS / Red)", { error: err.message });
  }
}

async function eliminarPorId() {
  const id = document.getElementById("id-objetivo").value;
  try {
    const res = await fetch(`${API_BASE}/productos/${id}/`, {
      method: "DELETE",
      headers: headersAuth(),
    });
    const data = res.status === 204 ? { mensaje: "Eliminado correctamente" } : await res.json();
    mostrar(res.status, data);
  } catch (err) {
    mostrar("BLOQUEADO (CORS / Red)", { error: err.message });
  }
}

document.getElementById("btn-login").addEventListener("click", login);
document.getElementById("btn-logout").addEventListener("click", logout);
document.getElementById("btn-listar").addEventListener("click", listarProductos);
document.getElementById("btn-crear").addEventListener("click", crearProducto);
document.getElementById("btn-invalido").addEventListener("click", enviarInvalido);
document.getElementById("btn-editar").addEventListener("click", editarPorId);
document.getElementById("btn-eliminar").addEventListener("click", eliminarPorId);
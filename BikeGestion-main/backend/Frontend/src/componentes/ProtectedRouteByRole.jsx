import { useEffect, useState } from "react";
import { Navigate, Outlet, useLocation, useNavigate } from "react-router-dom";
import { obtenerSesion } from "../utils/sesion";

/**
 * Componente que renderiza un toast flotante en la esquina inferior derecha.
 * Se usa para mostrar el mensaje de "No tienes permisos para acceder" antes
 * de redirigir al usuario.
 *
 * Mantiene el estilo del proyecto (negro/dorado) y se autodestruye tras
 * ``duracion`` ms. No depende de librerías externas.
 */
function ToastPermiso({ mensaje, duracion = 4000 }) {
  const [visible, setVisible] = useState(true);

  useEffect(() => {
    const timer = setTimeout(() => setVisible(false), duracion);
    return () => clearTimeout(timer);
  }, [duracion]);

  if (!visible) return null;

  return (
    <div
      role="alert"
      className="fixed bottom-6 right-6 z-[100] flex items-center gap-3 rounded border-l-4 border-[#ffb4ab] bg-[#1a0e0e] px-4 py-3 text-sm text-white shadow-lg"
    >
      <span className="material-symbols-outlined text-[#ffb4ab]">block</span>
      <span className="font-mono">{mensaje}</span>
    </div>
  );
}

/**
 * Guard de ruta por rol.
 *
 * Props:
 *   - ``rolesPermitidos``: array de ``id_rol`` aceptidos (ej. ``[2]`` para admin).
 *
 * Comportamiento:
 *   1. Si NO hay sesión -> redirige a ``/inicio_sesion`` (igual que ProtectedRoute).
 *   2. Si hay sesión pero el rol del usuario NO está en ``rolesPermitidos``
 *      -> redirige a ``/dashboard`` y muestra un toast "No tienes permisos
 *      para acceder".
 *   3. Si pasa ambas validaciones, renderiza ``<Outlet />``.
 *
 * NOTA: el toast se renderiza con ``sessionStorage`` para sobrevivir al
 * redirect (de lo contrario React desmonta el árbol antes de que se vea).
 */
function ProtectedRouteByRole({ rolesPermitidos }) {
  const navigate = useNavigate();
  const location = useLocation();
  const sesion = obtenerSesion();
  const rolSesion = Number(sesion?.rol);

  // Sin sesión -> a login.
  if (!sesion) {
    return <Navigate to="/inicio_sesion" replace />;
  }

  // Con sesión pero rol incorrecto -> dashboard + toast.
  const rolesValidos = Array.isArray(rolesPermitidos) ? rolesPermitidos : [];
  if (!rolesValidos.includes(rolSesion)) {
    const mensaje = "No tienes permisos para acceder";
    // Guardamos el mensaje en sessionStorage para que el destino lo muestre
    // tras el redirect (este componente se desmonta).
    try {
      sessionStorage.setItem(
        "toast_permiso",
        JSON.stringify({ mensaje, ts: Date.now() }),
      );
    } catch {
      // sessionStorage puede no estar disponible en SSR o entornos raros;
      // si falla, simplemente no se muestra el toast.
    }
    // Sólo redirigimos si NO estamos ya en /dashboard para evitar bucles.
    if (location.pathname !== "/dashboard") {
      return <Navigate to="/dashboard" replace />;
    }
  }

  return <Outlet />;
}

/**
 * Componente auxiliar para montar en el PanelLayout y mostrar el toast
 * pendiente que dejó ProtectedRouteByRole tras un redirect.
 *
 * Se lee de ``sessionStorage`` y se borra tras unos milisegundos. Lo carga
 * una sola vez al montarse.
 */
export function ToastPermisoPendiente() {
  const [info, setInfo] = useState(null);

  useEffect(() => {
    let mensaje = null;
    try {
      const raw = sessionStorage.getItem("toast_permiso");
      if (raw) {
        const parsed = JSON.parse(raw);
        // Descartar toasts viejos (>10s) por seguridad.
        if (Date.now() - (parsed?.ts ?? 0) < 10000) {
          mensaje = parsed.mensaje;
        }
        sessionStorage.removeItem("toast_permiso");
      }
    } catch {
      // ignore
    }
    if (mensaje) setInfo({ mensaje });
  }, []);

  if (!info) return null;
  return <ToastPermiso mensaje={info.mensaje} />;
}

export default ProtectedRouteByRole;
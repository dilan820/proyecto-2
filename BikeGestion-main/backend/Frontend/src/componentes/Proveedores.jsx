import { useState } from "react";

// Paleta de colores original del diseño (modo oscuro, acento amarillo)
const COLORS = {
  background: "#0a0a0a",
  surface: "#121212",
  surfaceContainer: "#141414",
  surfaceContainerHigh: "#1c1c1c",
  cardBg: "#1E1E1E",
  primary: "#FFEE00",
  onSurfaceVariant: "#a1a1aa",
  outline: "#3f3f46",
  outlineVariant: "#27272a",
  error: "#ff5252",
};

const initialProveedores = [
  {
    nombre: "Shimano Components",
    categoria: "",
    logo: "https://lh3.googleusercontent.com/aida-public/AB6AXuBEzzyCpu56CW2JsApe9r3T6jRIXHHk0ksHnmNXGLAlqJ3PLXjTlUYkO65sV6fKmmCRLdwZOF16IUNBBhrrfb8qWlH8wuQ_enwwmj-wJqXkNZ951nUVQXzX4TSJxUY4g2xh05SIw8qi1ojYTQIgNoK00077nxcyZxgDmptAMUgCJj44i2_OTfPFfOA-y1Qj-RqR6S3Iq6KXblEdIefTnddPYsmW4rFvHwdrqspCRmC-AjLxA_-NWPyPL5hI4WRQ6aHWkyO-MRkP5O0J",
  },
  {
    nombre: "SRAM Drivetrains",
    categoria: "",
    logo: "https://lh3.googleusercontent.com/aida-public/AB6AXuD7aKACKiaekpYJzmlhndbZm140SCm0Kup2YA3p-tNepqbSkS0i2Zn0PzIqq-lVltXLPlrT-61ZFU7kjgqJ5537LnUVT_TVmBwDarlYIw_WorMl9Z0KsxzWVF7hm_OP4JoTq_j4gmJ8k0EuuR0HxkQTi4atchlbZlp8T33mEC-XG8_OUFRxihSvfArlPCu_bEL5Jj_xnPfFqrqFkDVhiAug4w28Asg4j2uf0yZt98R0FP6OhQdwWvGDmJzBFCl_hTan6U6F9Y78MGIy",
  },
  {
    nombre: "Trek Performance",
    categoria: "",
    logo: "https://lh3.googleusercontent.com/aida-public/AB6AXuCV5LA2xC_EAy9HeNvcFl6htIPCEq89U8gL-3SOo-vLsvQFovsKMuteEpnmRc99A8xoZoxvP8oEpwi0UaE-12pu2OsmQKNvm-eHFPMIUyaPLPfjNf15pN1iJy9NdNHrbVVis813jca7o36hoBauniimJSdE9OrAtU04wdehFMLJD6JCPHmKJLj7da0RXpnlmXIg4HpDp41TAArtxV3s6Y2-rseSWxrGunE2OLcJ5xP7IARs7g0taIdrJXDh3PJFgA4hMgWChEuByLMS",
  },
  {
    nombre: "Specialized Racing",
    categoria: "",
    logo: "https://lh3.googleusercontent.com/aida-public/AB6AXuAdMqQtpL2miqmI0c3inUfoOOpGYSQbcHD8OQS4TXlq00K7wlSvX9T1a5p-QyA8448ZRM83IV1Dv0A_gQ555NI2ik0q7r7HLCRtFSpibmz1_Hnc8HsI7VTfQTtdsxWf-TdEkDTZnaY-scVnFVzFsWudqKVhB9KKuL4XJhRUrv4eA60g2jO5HJtx_VDJ3_vT3RM_sik5zFxiJNrMkcB7slD80FVAIQAtAl7JV6Dk1KVRdMuuuH-JTRrKCfBti-77M9yK0Co9NgOiN2Z_",
  },
];

function SupplierCard({ proveedor, onAbrirCompra }) {
  const [hover, setHover] = useState(false);
  return (
    <div
      onClick={() => onAbrirCompra(proveedor.nombre)}
      onMouseEnter={() => setHover(true)}
      onMouseLeave={() => setHover(false)}
      style={{
        backgroundColor: COLORS.cardBg,
        border: `1px solid ${hover ? COLORS.primary : "rgba(255,255,255,0.05)"}`,
        cursor: "pointer",
        overflow: "hidden",
        transition: "all 0.3s ease",
      }}
    >
      <div
        style={{
          height: 192,
          position: "relative",
          backgroundColor: "#000",
          display: "flex",
          alignItems: "center",
          justifyContent: "center",
          padding: 32,
        }}
      >
        {proveedor.logo ? (
          <img
            alt={proveedor.nombre}
            src={proveedor.logo}
            style={{
              width: "100%",
              height: "auto",
              objectFit: "contain",
              filter: hover ? "none" : "grayscale(1)",
              transition: "filter 0.3s ease",
            }}
          />
        ) : (
          <div style={{ textAlign: "center" }}>
            <span
              className="material-symbols-outlined"
              style={{
                color: hover ? COLORS.primary : "rgba(255,255,255,0.2)",
                fontSize: 32,
                display: "block",
                marginBottom: 8,
              }}
            >
              handshake
            </span>
            <span
              style={{
                fontFamily: "'Space Grotesk', sans-serif",
                fontSize: 12,
                letterSpacing: "0.08em",
                color: "rgba(255,255,255,0.6)",
                textTransform: "uppercase",
              }}
            >
              {proveedor.nombre}
            </span>
          </div>
        )}
      </div>
      <div
        style={{
          padding: 16,
          borderTop: "1px solid rgba(255,255,255,0.05)",
          backgroundColor: hover ? COLORS.primary : "transparent",
          transition: "background-color 0.2s ease",
        }}
      >
        <div
          style={{
            display: "flex",
            justifyContent: "space-between",
            alignItems: "center",
          }}
        >
          <span
            style={{
              fontFamily: "'Space Grotesk', sans-serif",
              fontWeight: 700,
              textTransform: "uppercase",
              fontSize: 10,
              letterSpacing: "0.08em",
              color: hover ? "#000" : "rgba(255,255,255,0.7)",
            }}
          >
            {proveedor.nombre}
            {proveedor.categoria ? ` (${proveedor.categoria})` : ""}
          </span>
          <span
            className="material-symbols-outlined"
            style={{ color: hover ? "#000" : "rgba(255,255,255,0.3)" }}
          >
            arrow_forward
          </span>
        </div>
      </div>
    </div>
  );
}

export default function Proveedores() {
  const [proveedores, setProveedores] = useState(initialProveedores);
  const [modalAbierto, setModalAbierto] = useState(false);
  const [form, setForm] = useState({
    nombre: "",
    categoria: "",
    telefono: "",
    correo: "",
    nit: "",
    direccion: "",
    logo: "",
  });

  const handleChange = (field) => (e) =>
    setForm((prev) => ({ ...prev, [field]: e.target.value }));

  const abrirCompra = (proveedor) => {
    alert("Abriendo terminal técnica para: " + proveedor);
  };

  const cerrarModal = () => {
    setModalAbierto(false);
    setForm({
      nombre: "",
      categoria: "",
      telefono: "",
      correo: "",
      nit: "",
      direccion: "",
      logo: "",
    });
  };

  const guardarProveedor = (e) => {
    e.preventDefault();
    const nuevo = {
      nombre: form.nombre,
      categoria: form.categoria,
      logo: form.logo,
    };
    setProveedores((prev) => [nuevo, ...prev]);
    cerrarModal();
  };

  const inputStyle = {
    width: "100%",
    backgroundColor: "rgba(0,0,0,0.4)",
    border: "1px solid rgba(255,255,255,0.05)",
    color: "#fff",
    fontSize: 14,
    padding: "12px 16px",
  };

  const labelStyle = {
    display: "block",
    fontSize: 10,
    fontFamily: "'Space Grotesk', sans-serif",
    fontWeight: 700,
    textTransform: "uppercase",
    letterSpacing: "0.08em",
    color: "rgba(255,255,255,0.4)",
    marginBottom: 8,
  };

  return (
    <div
      style={{
        fontFamily: "'Inter', sans-serif",
        backgroundColor: COLORS.background,
        color: "#e5e2e1",
      }}
    >
      {/* El margin-left ya lo provee PanelLayout via ml-64 en <main>,
          aquí no duplicamos márgenes. */}
      <div style={{ maxWidth: 1400, margin: "0 auto" }}>
        {/* Section header */}
            <div
              style={{
                marginBottom: 48,
                display: "flex",
                flexWrap: "wrap",
                alignItems: "center",
                justifyContent: "space-between",
                gap: 24,
              }}
            >
              <div>
                <h1
                  style={{
                    fontFamily: "'Space Grotesk', sans-serif",
                    fontSize: 28,
                    lineHeight: 1.1,
                    letterSpacing: "-0.02em",
                    fontWeight: 800,
                    color: COLORS.primary,
                    textTransform: "uppercase",
                    fontStyle: "italic",
                    marginBottom: 8,
                  }}
                >
                  Selección de Proveedor
                </h1>
                <div style={{ height: 4, width: 96, backgroundColor: COLORS.primary }} />
              </div>
              <button
                onClick={() => setModalAbierto(true)}
                style={{
                  background: "transparent",
                  border: `2px solid ${COLORS.primary}`,
                  color: COLORS.primary,
                  padding: "12px 24px",
                  fontSize: 11,
                  fontWeight: 900,
                  textTransform: "uppercase",
                  letterSpacing: "0.08em",
                  fontFamily: "'Space Grotesk', sans-serif",
                  display: "flex",
                  alignItems: "center",
                  gap: 8,
                  cursor: "pointer",
                  borderRadius: 8,
                }}
              >
                <span className="material-symbols-outlined" style={{ fontSize: 14 }}>
                  add
                </span>
                AÑADIR PROVEEDOR
              </button>
            </div>

            {/* Supplier grid */}
            <div
              style={{
                display: "grid",
                gridTemplateColumns: "repeat(auto-fit, minmax(220px, 1fr))",
                gap: 24,
                marginBottom: 48,
              }}
            >
              {proveedores.map((p, idx) => (
                <SupplierCard key={p.nombre + idx} proveedor={p} onAbrirCompra={abrirCompra} />
              ))}
            </div>

            {/* Bento section */}
            <div
              style={{
                display: "grid",
                gridTemplateColumns: "repeat(12, 1fr)",
                gap: 24,
              }}
            >
              {/* Recent shipments */}
              <div
                style={{
                  gridColumn: "span 12 / span 12",
                  backgroundColor: COLORS.surfaceContainer,
                  border: "1px solid rgba(255,255,255,0.1)",
                  padding: 24,
                }}
                className="lg-col-8"
              >
                <div
                  style={{
                    display: "flex",
                    justifyContent: "space-between",
                    alignItems: "flex-end",
                    marginBottom: 24,
                  }}
                >
                  <h3
                    style={{
                      fontFamily: "'Space Grotesk', sans-serif",
                      fontWeight: 900,
                      textTransform: "uppercase",
                      fontSize: 11,
                      letterSpacing: "0.08em",
                      color: COLORS.primary,
                    }}
                  >
                    Estado de Envíos Recientes
                  </h3>
                  <button
                    style={{
                      background: "none",
                      border: "none",
                      fontSize: 9,
                      color: "rgba(255,255,255,0.4)",
                      textTransform: "uppercase",
                      fontWeight: 700,
                      fontFamily: "'Space Grotesk', sans-serif",
                      cursor: "pointer",
                    }}
                  >
                    Ver Todo
                  </button>
                </div>
                <div style={{ display: "flex", flexDirection: "column", gap: 8 }}>
                  <div
                    style={{
                      display: "flex",
                      alignItems: "center",
                      justifyContent: "space-between",
                      padding: 16,
                      backgroundColor: COLORS.surfaceContainerHigh,
                      borderLeft: `4px solid ${COLORS.primary}`,
                    }}
                  >
                    <div style={{ display: "flex", alignItems: "center", gap: 16 }}>
                      <span className="material-symbols-outlined" style={{ color: COLORS.primary }}>
                        local_shipping
                      </span>
                      <div>
                        <p style={{ fontFamily: "'Space Grotesk', sans-serif", fontWeight: 700, fontSize: 10, textTransform: "uppercase", margin: 0 }}>
                          Shimano Order #4492
                        </p>
                        <p style={{ fontSize: 9, color: "rgba(255,255,255,0.4)", textTransform: "uppercase", fontWeight: 700, letterSpacing: "0.05em", margin: 0 }}>
                          12x Dura-Ace Groupset
                        </p>
                      </div>
                    </div>
                    <div style={{ textAlign: "right" }}>
                      <p style={{ fontFamily: "'Space Grotesk', sans-serif", color: COLORS.primary, fontSize: 10, fontWeight: 900, textTransform: "uppercase", margin: 0 }}>
                        En Tránsito
                      </p>
                      <p style={{ fontSize: 9, color: "rgba(255,255,255,0.4)", textTransform: "uppercase", fontWeight: 700, letterSpacing: "0.05em", margin: 0 }}>
                        ETA: 2h 45m
                      </p>
                    </div>
                  </div>
                  <div
                    style={{
                      display: "flex",
                      alignItems: "center",
                      justifyContent: "space-between",
                      padding: 16,
                      backgroundColor: "rgba(0,0,0,0.4)",
                      borderLeft: "4px solid #22c55e",
                    }}
                  >
                    <div style={{ display: "flex", alignItems: "center", gap: 16 }}>
                      <span className="material-symbols-outlined" style={{ color: "#22c55e" }}>
                        check_circle
                      </span>
                      <div>
                        <p style={{ fontFamily: "'Space Grotesk', sans-serif", fontWeight: 700, fontSize: 10, textTransform: "uppercase", margin: 0 }}>
                          SRAM Stock Refill
                        </p>
                        <p style={{ fontSize: 9, color: "rgba(255,255,255,0.4)", textTransform: "uppercase", fontWeight: 700, letterSpacing: "0.05em", margin: 0 }}>
                          24x Red eTap AXS Batteries
                        </p>
                      </div>
                    </div>
                    <div style={{ textAlign: "right" }}>
                      <p style={{ fontFamily: "'Space Grotesk', sans-serif", color: "#22c55e", fontSize: 10, fontWeight: 900, textTransform: "uppercase", margin: 0 }}>
                        Entregado
                      </p>
                      <p style={{ fontSize: 9, color: "rgba(255,255,255,0.4)", textTransform: "uppercase", fontWeight: 700, letterSpacing: "0.05em", margin: 0 }}>
                        Hace 4 horas
                      </p>
                    </div>
                  </div>
                </div>
              </div>

              {/* Stock alerts */}
              <div
                style={{
                  gridColumn: "span 12 / span 12",
                  backgroundColor: COLORS.surfaceContainer,
                  border: "1px solid rgba(255,255,255,0.1)",
                  padding: 24,
                  position: "relative",
                  overflow: "hidden",
                }}
              >
                <div style={{ position: "relative", zIndex: 10 }}>
                  <div style={{ display: "flex", alignItems: "center", gap: 8, marginBottom: 24 }}>
                    <span className="material-symbols-outlined" style={{ color: COLORS.primary }}>
                      warning
                    </span>
                    <h3
                      style={{
                        fontFamily: "'Space Grotesk', sans-serif",
                        fontWeight: 900,
                        textTransform: "uppercase",
                        fontSize: 11,
                        letterSpacing: "0.08em",
                        color: COLORS.primary,
                      }}
                    >
                      Alertas de Stock
                    </h3>
                  </div>
                  <div style={{ display: "flex", flexDirection: "column", gap: 16 }}>
                    {[
                      { nombre: "Pastillas de Freno Sinter", estado: "Crítico (2)", color: COLORS.error },
                      { nombre: "Cadenas HG-901 11v", estado: "Bajo (12)", color: "#eab308" },
                      { nombre: "Tubeless Sealant 1L", estado: "Bajo (5)", color: "#eab308" },
                    ].map((item) => (
                      <div
                        key={item.nombre}
                        style={{
                          display: "flex",
                          justifyContent: "space-between",
                          borderBottom: "1px solid rgba(255,255,255,0.05)",
                          paddingBottom: 8,
                        }}
                      >
                        <span style={{ fontSize: 10, color: "rgba(255,255,255,0.7)", fontFamily: "'Space Grotesk', sans-serif", textTransform: "uppercase" }}>
                          {item.nombre}
                        </span>
                        <span style={{ fontSize: 10, fontWeight: 700, color: item.color, textTransform: "uppercase", fontFamily: "'Space Grotesk', sans-serif" }}>
                          {item.estado}
                        </span>
                      </div>
                    ))}
                    <button
                      onClick={() => abrirCompra("Orden General")}
                      style={{
                        width: "100%",
                        marginTop: 16,
                        padding: "8px 0",
                        border: `1px solid rgba(255,238,0,0.3)`,
                        backgroundColor: "transparent",
                        color: COLORS.primary,
                        textTransform: "uppercase",
                        fontFamily: "'Space Grotesk', sans-serif",
                        fontWeight: 900,
                        fontSize: 10,
                        cursor: "pointer",
                      }}
                    >
                      Generar Orden Sugerida
                    </button>
                  </div>
                </div>
              </div>
            </div>
          </div>

      {/* FAB */}
      <button
        style={{
          position: "fixed",
          bottom: 32,
          right: 32,
          width: 56,
          height: 56,
          backgroundColor: COLORS.primary,
          color: "#000",
          border: "none",
          boxShadow: "0px 0px 20px rgba(255,238,0,0.4)",
          display: "flex",
          alignItems: "center",
          justifyContent: "center",
          cursor: "pointer",
          zIndex: 50,
        }}
      >
        <span className="material-symbols-outlined">barcode_scanner</span>
      </button>

      {/* Modal: nuevo proveedor */}
      {modalAbierto && (
        <div
          style={{
            position: "fixed",
            inset: 0,
            zIndex: 50,
            display: "flex",
            alignItems: "center",
            justifyContent: "center",
            padding: 16,
          }}
        >
          <div
            onClick={cerrarModal}
            style={{
              position: "absolute",
              inset: 0,
              backgroundColor: "rgba(0,0,0,0.8)",
              backdropFilter: "blur(4px)",
            }}
          />
          <div
            style={{
              position: "relative",
              backgroundColor: COLORS.surfaceContainer,
              border: "1px solid rgba(255,255,255,0.1)",
              width: "100%",
              maxWidth: 800,
              padding: 32,
              boxShadow: "0 20px 50px rgba(0,0,0,0.5)",
              zIndex: 10,
              color: "#e5e2e1",
            }}
          >
            <div style={{ display: "flex", justifyContent: "space-between", alignItems: "flex-start", marginBottom: 24 }}>
              <div>
                <h2 style={{ color: COLORS.primary, fontWeight: 700, textTransform: "uppercase", letterSpacing: "0.05em", fontSize: 12, fontFamily: "'Space Grotesk', sans-serif" }}>
                  AGREGAR NUEVO PROVEEDOR
                </h2>
                <p style={{ fontSize: 12, color: "rgba(255,255,255,0.4)", marginTop: 4 }}>
                  Registre los datos principales para crear una nueva tarjeta de proveedor.
                </p>
              </div>
              <div style={{ display: "flex", alignItems: "center", gap: 16 }}>
                <span style={{ fontSize: 10, fontWeight: 700, letterSpacing: "0.08em", color: "rgba(255,255,255,0.4)", fontFamily: "'Space Grotesk', sans-serif" }}>
                  {proveedores.length} PROVEEDORES AGREGADOS
                </span>
                <button
                  onClick={cerrarModal}
                  style={{ background: "none", border: "none", color: "rgba(255,255,255,0.4)", cursor: "pointer" }}
                >
                  <span className="material-symbols-outlined" style={{ fontSize: 14 }}>
                    close
                  </span>
                </button>
              </div>
            </div>

            <form onSubmit={guardarProveedor} style={{ display: "flex", flexDirection: "column", gap: 24 }}>
              <div
                style={{
                  display: "grid",
                  gridTemplateColumns: "repeat(auto-fit, minmax(220px, 1fr))",
                  gap: 16,
                }}
              >
                <div>
                  <label style={labelStyle}>NOMBRE DEL PROVEEDOR</label>
                  <input
                    type="text"
                    required
                    placeholder="Ej: Giant Colombia"
                    value={form.nombre}
                    onChange={handleChange("nombre")}
                    style={inputStyle}
                  />
                </div>
                <div>
                  <label style={labelStyle}>CATEGORIA</label>
                  <input
                    type="text"
                    required
                    placeholder="Bicicletas, repuestos..."
                    value={form.categoria}
                    onChange={handleChange("categoria")}
                    style={inputStyle}
                  />
                </div>
                <div>
                  <label style={labelStyle}>TELEFONO</label>
                  <input
                    type="text"
                    placeholder="+57 300 000 0000"
                    value={form.telefono}
                    onChange={handleChange("telefono")}
                    style={inputStyle}
                  />
                </div>
                <div>
                  <label style={labelStyle}>CORREO</label>
                  <input
                    type="email"
                    placeholder="ventas@proveedor.com"
                    value={form.correo}
                    onChange={handleChange("correo")}
                    style={inputStyle}
                  />
                </div>
                <div>
                  <label style={labelStyle}>NIT / DOCUMENTO</label>
                  <input
                    type="text"
                    placeholder="900.123.456-7"
                    value={form.nit}
                    onChange={handleChange("nit")}
                    style={inputStyle}
                  />
                </div>
                <div>
                  <label style={labelStyle}>DIRECCION</label>
                  <input
                    type="text"
                    placeholder="Direccion comercial"
                    value={form.direccion}
                    onChange={handleChange("direccion")}
                    style={inputStyle}
                  />
                </div>
                <div>
                  <label style={labelStyle}>LOGO OPCIONAL</label>
                  <input
                    type="url"
                    placeholder="URL de imagen"
                    value={form.logo}
                    onChange={handleChange("logo")}
                    style={inputStyle}
                  />
                </div>
                <div style={{ display: "flex", alignItems: "flex-end" }}>
                  <button
                    type="submit"
                    style={{
                      width: "100%",
                      backgroundColor: COLORS.primary,
                      color: "#000",
                      border: "none",
                      padding: "14px 0",
                      fontSize: 11,
                      fontWeight: 900,
                      textTransform: "uppercase",
                      letterSpacing: "0.08em",
                      fontFamily: "'Space Grotesk', sans-serif",
                      cursor: "pointer",
                      display: "flex",
                      alignItems: "center",
                      justifyContent: "center",
                      gap: 8,
                    }}
                  >
                    <span className="material-symbols-outlined" style={{ fontSize: 16 }}>
                      badge
                    </span>
                    GUARDAR PROVEEDOR
                  </button>
                </div>
              </div>
            </form>
          </div>
        </div>
      )}
    </div>
  );
}

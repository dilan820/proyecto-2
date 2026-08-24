import "../App.css";

function Ventas() {
  return (
    <>
      {/* Contenedor de la barra lateral (Sidebar) */}
      <aside className="fixed inset-y-0 left-0 w-80 bg-[#131313] flex flex-col border-r border-[#353534]/15 pt-6 z-50">
        <div className="px-6 mb-10">
          <h1 className="text-[#fde01a] italic font-bold tracking-tighter text-2xl headline-kinetic">
            Gestión de Tienda
          </h1>
          <p className="text-on-surface-variant text-xs font-medium uppercase tracking-widest mt-1">
            Gestión Profesional
          </p>
        </div>

        <nav className="flex-1 space-y-1 px-3">
          <a href="dashboard.html" className="flex items-center px-4 py-3 hover:bg-[#353534]/40 transition-colors duration-200 group">
            <span className="material-symbols-outlined mr-3 text-[#fde01a]">dashboard</span>
            <span className="text-sm font-semibold text-[#e5e2e1]">Dashboard</span>
          </a>
          <a href="inventario.html" className="flex items-center px-4 py-3 hover:bg-[#353534]/40 transition-colors duration-200 group">
            <span className="material-symbols-outlined mr-3 text-[#fde01a]">inventory_2</span>
            <span className="text-sm font-semibold text-[#e5e2e1]">Inventario</span>
          </a>
          <a href="ventas.html" className="flex items-center px-4 py-3 border-r-2 border-[#fde01a] bg-gradient-to-r from-[#fde01a]/10 to-transparent transition-colors duration-200 group">
            <span className="material-symbols-outlined mr-3 text-[#fde01a]">receipt_long</span>
            <span className="text-sm font-semibold text-[#e5e2e1]">Ventas/Cotizaciones</span>
          </a>
          <a href="compras.html" className="flex items-center px-4 py-3 hover:bg-[#353534]/40 transition-colors duration-200 group">
            <span className="material-symbols-outlined mr-3 text-[#fde01a]">shopping_cart</span>
            <span className="text-sm font-semibold text-[#e5e2e1]">Compras/Proveedores</span>
          </a>
          <a href="clientes.html" className="flex items-center px-4 py-3 hover:bg-[#353534]/40 transition-colors duration-200 group">
            <span className="material-symbols-outlined mr-3 text-[#fde01a]">group</span>
            <span className="text-sm font-semibold text-[#e5e2e1]">Clientes</span>
          </a>
          <a href="empleados.html" className="flex items-center px-4 py-3 hover:bg-[#353534]/40 transition-colors duration-200 group">
            <span className="material-symbols-outlined mr-3 text-[#fde01a]">badge</span>
            <span className="text-sm font-semibold text-[#e5e2e1]">Empleados</span>
          </a>
          <a href="reportes.html" className="flex items-center px-4 py-3 hover:bg-[#353534]/40 transition-colors duration-200 group">
            <span className="material-symbols-outlined mr-3 text-[#fde01a]">assessment</span>
            <span className="text-sm font-semibold text-[#e5e2e1]">Reportes</span>
          </a>
        </nav>

        <div className="px-4 mt-auto mb-6">
          <button id="btn-nueva-venta" className="w-full bg-primary-container text-on-primary py-3 rounded-lg font-bold uppercase text-xs tracking-wider flex items-center justify-center gap-2 shadow-[0px_4px_16px_rgba(253,224,26,0.2)] active:scale-95 transition-transform">
            <span className="material-symbols-outlined text-sm">add_circle</span>
            <span>Nueva Venta</span>
          </button>
          <div className="mt-6 flex items-center gap-3 px-2">
            <div className="w-10 h-10 rounded-full bg-surface-container-highest overflow-hidden border border-outline-variant/30">
              <img className="w-full h-full object-cover" alt="Store Manager Profile Avatar" src="https://lh3.googleusercontent.com/aida-public/AB6AXuBoxSLHNZ59bB3ByimrhcdXL1-Gq-kP1Pa4iaI0BrlDP29VH30Qy97fHnHmoO89c9O6NPTk7Muns6XxZGZLGjKnrO0Yxh5MxiKDI9TdnjrwcFUrfPT9-PUWN26wadWvL1eQswBcbZxZ9RCgBntpozKq8XX1JZG6WvJMzDm4PtU7lXDFtjDgLX3iPxxOsrPkj65l8u6OhDLiJHW862wI98SZh3NCYrry3W9N4MUmpKsms7b2FyT6RIDq07qVbN6YXu1kkOvj68_NR-Q" />
            </div>
            <div className="flex flex-col">
              <span className="text-xs font-bold text-on-surface">Alex Rivera</span>
              <span className="text-[10px] text-on-surface-variant">Gerente de Tienda</span>
              <a href="inicio_sesion.html" className="text-[10px] text-[#fde01a] font-bold uppercase tracking-wider mt-1 hover:underline">
                Cerrar Sesión
              </a>
            </div>
          </div>
        </div>
      </aside>

      {/* Header Principal */}
      <header className="fixed top-0 right-0 left-80 h-16 bg-[#131313]/80 backdrop-blur-xl z-50 flex justify-between items-center px-8 border-b border-[#353534]/15">
        <div className="flex items-center gap-6">
          <h2 className="headline-kinetic text-xl text-white">Bike<span className="text-[#fde01a]">Gestión</span></h2>
          <div className="h-6 w-px bg-outline-variant/20"></div>
          <div className="flex items-center gap-2 text-[#fde01a] font-bold">
            <span className="material-symbols-outlined text-sm">store</span>
            <span className="text-sm font-bold text-[#fde01a]">Tienda Principal Bogota</span>
          </div>
        </div>
        <div className="flex items-center gap-4">
          <a href="inicio_sesion.html" className="text-xs font-bold uppercase tracking-widest text-on-surface-variant hover:text-[#fde01a] transition-all">
            Iniciar Sesión
          </a>
          <a href="registrar.html" className="bg-[#fde01a] text-black px-4 py-2 rounded-lg text-xs font-black uppercase italic hover:scale-105 transition-all shadow-[0_0_15px_rgba(253,224,26,0.2)]">
            Registrarse
          </a>
          <span className="material-symbols-outlined text-[#e5e2e1] hover:text-[#fde01a] cursor-pointer transition-all">logout</span>
        </div>
      </header>

      {/* Contenido Principal */}
      <main className="ml-80 mt-16 p-8 min-h-[calc(100vh-64px)] bg-surface text-on-surface">
        <header className="mb-8">
          <h2 className="headline-kinetic text-4xl text-on-surface uppercase tracking-tighter">
            Punto de Venta y Cotizaciones Electrónicas
          </h2>
          <p className="text-on-surface-variant mt-1 font-medium italic opacity-70">
            Terminal de transacción de alto rendimiento
          </p>
        </header>

        <div className="grid grid-cols-12 gap-8 items-start">
          {/* Sección Izquierda: Filtros y Productos */}
          <section className="col-span-7 space-y-6">
            <div className="bg-surface-container-low p-4 rounded-xl flex gap-4 items-center">
              <div className="flex-1 relative">
                <span className="material-symbols-outlined absolute left-4 top-1/2 -translate-y-1/2 text-on-surface-variant">search</span>
                <input id="search-input" className="w-full bg-surface-container-lowest border-none focus:ring-1 focus:ring-primary-container pl-12 pr-4 py-3 rounded-lg text-sm placeholder:text-on-surface-variant/50 text-white" placeholder="Buscar por nombre, categoría o modelo..." type="text" />
              </div>
              <button className="bg-surface-container-highest px-4 py-3 rounded-lg flex items-center gap-2 text-sm font-bold border border-outline-variant/15 hover:bg-surface-bright transition-colors">
                <span className="material-symbols-outlined">barcode_scanner</span>
                Escanear
              </button>
            </div>

            <div id="category-filters" className="flex gap-3 overflow-x-auto no-scrollbar pb-2">
              <button data-category="all" className="filter-btn whitespace-nowrap px-6 py-2 bg-primary-container text-on-primary rounded-full text-xs font-black uppercase italic">
                Todo el Equipo
              </button>
              <button data-category="ruta" className="filter-btn whitespace-nowrap px-6 py-2 bg-surface-container-high text-on-surface-variant rounded-full text-xs font-bold uppercase hover:text-[#fde01a] transition-all">
                Bicicletas de Ruta
              </button>
              <button data-category="montaña" className="filter-btn whitespace-nowrap px-6 py-2 bg-surface-container-high text-on-surface-variant rounded-full text-xs font-bold uppercase hover:text-[#fde01a] transition-all">
                Montaña
              </button>
              <button data-category="componentes" className="filter-btn whitespace-nowrap px-6 py-2 bg-surface-container-high text-on-surface-variant rounded-full text-xs font-bold uppercase hover:text-[#fde01a] transition-all">
                Componentes
              </button>
              <button data-category="ropa" className="filter-btn whitespace-nowrap px-6 py-2 bg-surface-container-high text-on-surface-variant rounded-full text-xs font-bold uppercase hover:text-[#fde01a] transition-all">
                Ropa
              </button>
            </div>

            <div id="products-grid" className="grid grid-cols-3 gap-4">
              {/* Los productos dinámicos irían aquí */}
            </div>

            <div className="bg-surface-container-low p-5 rounded-xl border border-outline-variant/15 mt-6">
              <div className="flex justify-between items-center mb-4">
                <h3 className="text-sm font-bold uppercase tracking-wider text-primary-container italic flex items-center gap-2">
                  <span className="material-symbols-outlined text-sm">inventory</span> Historial de Cotizaciones Pendientes
                </h3>
                <span className="text-[10px] bg-surface-container-highest text-on-surface-variant px-2 py-0.5 rounded font-bold uppercase">
                  Módulo Vinculado
                </span>
              </div>
              <div className="overflow-x-auto">
                <table className="w-full text-left text-xs">
                  <thead>
                    <tr className="border-b border-outline-variant/20 text-on-surface-variant font-bold">
                      <th className="pb-2">Folio</th>
                      <th className="pb-2">Cliente</th>
                      <th className="pb-2">Total (c/IVA)</th>
                      <th className="pb-2">Fecha</th>
                      <th className="pb-2 text-right">Acción</th>
                    </tr>
                  </thead>
                  <tbody id="quotations-table-body" className="divide-y divide-outline-variant/10">
                    {/* Cotizaciones dinámicas */}
                  </tbody>
                </table>
              </div>
            </div>
          </section>

          {/* Sección Derecha: Carrito y Detalles del cliente */}
          <section className="col-span-5 flex flex-col gap-6 sticky top-24">
            <div className="bg-surface-container-high p-5 rounded-xl border-l-4 border-primary-container">
              <div className="flex justify-between items-center mb-4">
                <h3 className="text-sm font-bold uppercase tracking-wider text-primary-container italic">Detalles del Cliente</h3>
                <span className="text-[10px] bg-primary-container/10 text-primary-container px-2 py-0.5 rounded uppercase font-bold cursor-pointer">
                  Buscar Existente
                </span>
              </div>
              <div className="relative mb-3">
                <input id="client-name" className="w-full bg-surface-container-lowest border-none focus:ring-1 focus:ring-primary-container px-4 py-2 text-sm rounded-lg font-bold text-white" type="text" defaultValue="Julian Alvarez" />
                <span className="material-symbols-outlined absolute right-3 top-1/2 -translate-y-1/2 text-primary-container text-sm">person_search</span>
              </div>
              <div className="flex gap-4 text-[11px] text-on-surface-variant font-medium">
                <div className="flex items-center gap-1">
                  <span className="material-symbols-outlined text-sm">mail</span>
                  <input id="client-email" type="text" className="bg-transparent border-none p-0 text-xs w-28 focus:ring-0 text-on-surface-variant" defaultValue="julian.a@velo.com" />
                </div>
                <div className="flex items-center gap-1">
                  <span className="material-symbols-outlined text-sm">phone</span>
                  <input id="client-phone" type="text" className="bg-transparent border-none p-0 text-xs w-28 focus:ring-0 text-on-surface-variant" defaultValue="+57 311 000 2211" />
                </div>
              </div>
            </div>

            <div className="bg-surface-container-low rounded-xl flex flex-col h-[520px] overflow-hidden shadow-2xl">
              <div className="p-4 bg-surface-container-highest flex justify-between items-center">
                <div className="flex items-center gap-2">
                  <span className="material-symbols-outlined text-primary-container">shopping_cart</span>
                  <span className="headline-kinetic text-lg">Carrito Activo <span id="active-folio" className="text-xs text-[#fde01a] font-mono ml-1"></span></span>
                </div>
                <button id="clear-cart" className="text-error text-xs font-bold uppercase underline-offset-4 hover:underline">Limpiar Todo</button>
              </div>

              <div id="cart-items" className="flex-1 overflow-y-auto p-4 space-y-4">
                {/* Items agregados */}
              </div>

              <div className="px-4 pb-4">
                <label className="text-[10px] font-black uppercase tracking-wider text-on-surface-variant block mb-1">Notas de la Orden / Cotización</label>
                <textarea id="order-notes" className="w-full bg-surface-container-lowest border-none focus:ring-1 focus:ring-primary-container p-2 rounded-lg text-xs placeholder:text-on-surface-variant/40 text-on-surface resize-none h-14" placeholder="Garantías, ensamble o especificaciones..."></textarea>
              </div>

              <div className="p-4 bg-surface-container-high border-t border-outline-variant/10 space-y-2">
                <div className="flex justify-between text-xs text-on-surface-variant">
                  <span>Subtotal</span>
                  <span id="summary-subtotal" className="font-bold text-on-surface">$0.00</span>
                </div>
                <div className="flex justify-between text-xs text-on-surface-variant">
                  <span>IVA (19%)</span>
                  <span id="summary-iva" className="font-bold text-on-surface">$0.00</span>
                </div>
                <div className="h-px bg-outline-variant/10 my-2"></div>
                <div className="flex justify-between items-baseline">
                  <span className="text-xs font-black uppercase tracking-wider text-primary-container italic">Total</span>
                  <span id="summary-total" className="text-2xl font-black text-[#fde01a] headline-kinetic">$0.00</span>
                </div>
              </div>

              <div className="p-4 bg-surface-container-lowest grid grid-cols-2 gap-3 border-t border-outline-variant/10">
                <button id="btn-cotizar" className="bg-surface-container-highest text-on-surface py-3 rounded-lg text-xs font-black uppercase tracking-wider hover:bg-surface-bright transition-colors flex items-center justify-center gap-2 border border-outline-variant/20">
                  <span className="material-symbols-outlined text-sm">request_quote</span> Cotizar
                </button>
                <button id="btn-cobrar" className="bg-primary-container text-on-primary py-3 rounded-lg text-xs font-black uppercase tracking-wider flex items-center justify-center gap-2 shadow-[0px_4px_16px_rgba(253,224,26,0.2)] hover:scale-[1.02] active:scale-95 transition-all">
                  <span className="material-symbols-outlined text-sm">point_of_sale</span> Cobrar Venta
                </button>
              </div>
            </div>
          </section>
        </div>
      </main>
    </>
  );
}

export default Ventas;

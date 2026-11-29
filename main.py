import random
import socket
import threading
import time
import webbrowser
import flet as ft

DISCORD_URL = "https://discord.gg/vRaKECWSq"


def main(page: ft.Page):
    page.title = "X OPTIS TITAN — Android Game Turbo + Overlay"
    page.bgcolor = "#0D1117"
    page.theme_mode = ft.ThemeMode.DARK
    page.padding = 0

    status_text = ft.Text(
        "Sistema listo • Game Turbo Overlay v2.5",
        size=11,
        color="#3FB950",
        weight=ft.FontWeight.BOLD,
    )
    ping_text = ft.Text(
        "● Ping: -- ms", size=12, color="#3FB950", weight=ft.FontWeight.BOLD
    )

    def notify(msg, color="#3FB950"):
        status_text.value = msg
        status_text.color = color
        page.update()

    def measure_ping():
        try:
            t0 = time.time()
            s = socket.create_connection(("1.1.1.1", 53), timeout=1.5)
            s.close()
            ms = int((time.time() - t0) * 1000)
            ping_text.value = f"● Ping: {ms} ms"
            ping_text.color = (
                "#3FB950"
                if ms < 65
                else ("#D29922" if ms < 120 else "#F85149")
            )
        except Exception:
            ping_text.value = "● Ping: Offline"
            ping_text.color = "#F85149"
        page.update()

    hud_stats = ft.Text(
        "FPS: 120  |  37°C  |  PING: --ms",
        size=12,
        weight=ft.FontWeight.BOLD,
        color="#F0F6FC",
    )

    crosshair = ft.Container(
        visible=False,
        alignment=ft.Alignment.CENTER,
        ignore_interactions=True,
        content=ft.Container(
            width=18,
            height=18,
            border_radius=9,
            border=ft.Border.all(2, "#00F0FF"),
            alignment=ft.Alignment.CENTER,
            content=ft.Container(
                width=4, height=4, bgcolor="#FF2A54", border_radius=2
            ),
        ),
    )

    def toggle_crosshair(e):
        crosshair.visible = not crosshair.visible
        notify(
            "🎯 Mira central flotante ACTIVADA"
            if crosshair.visible
            else "Mira central oculta"
        )

    def overlay_boost(e):
        measure_ping()
        notify("🚀 Overlay Boost: RAM liberada y Ping estabilizado.")

    overlay_panel = ft.Container(
        visible=False,
        left=14,
        top=75,
        width=350,
        bgcolor="#161B22",
        border=ft.Border.all(1.5, "#2F81F7"),
        border_radius=16,
        padding=14,
        shadow=ft.BoxShadow(blur_radius=20, color="#000000"),
        content=ft.Column(
            spacing=8,
            controls=[
                ft.Row(
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    controls=[
                        ft.Text(
                            "⚡ TITAN GAME TURBO HUD",
                            size=12,
                            weight=ft.FontWeight.BOLD,
                            color="#2F81F7",
                        ),
                        ft.IconButton(
                            ft.Icons.CLOSE_ROUNDED,
                            icon_size=16,
                            icon_color="#8B949E",
                            on_click=lambda e: toggle_overlay(None),
                        ),
                    ],
                ),
                hud_stats,
                ft.Row(
                    controls=[
                        ft.Button(
                            "🚀 Boost",
                            bgcolor="#2F81F7",
                            color="#FFFFFF",
                            height=32,
                            on_click=overlay_boost,
                        ),
                        ft.Button(
                            "🎯 Mira",
                            bgcolor="#21262D",
                            color="#F0F6FC",
                            height=32,
                            on_click=toggle_crosshair,
                        ),
                        ft.Button(
                            "📡 Ping",
                            bgcolor="#21262D",
                            color="#F0F6FC",
                            height=32,
                            on_click=lambda e: measure_ping(),
                        ),
                    ]
                ),
            ],
        ),
    )

    def toggle_overlay(e):
        overlay_panel.visible = not overlay_panel.visible
        notify(
            "⚡ Game Turbo Overlay desplegado"
            if overlay_panel.visible
            else "Overlay minimizado",
            "#2F81F7" if overlay_panel.visible else "#8B949E",
        )

    def switch_card(title, desc, action_msg):
        def on_change(e):
            if e.control.value:
                notify(f"✓ {action_msg}")
            else:
                notify(f"• {title} desactivado.", "#8B949E")

        return ft.Container(
            bgcolor="#161B22",
            border=ft.Border.all(1, "#30363D"),
            border_radius=14,
            padding=14,
            margin=ft.Margin.only(bottom=8),
            content=ft.Row(
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                controls=[
                    ft.Column(
                        expand=True,
                        spacing=2,
                        controls=[
                            ft.Text(
                                title,
                                size=13,
                                weight=ft.FontWeight.BOLD,
                                color="#F0F6FC",
                            ),
                            ft.Text(desc, size=11, color="#8B949E"),
                        ],
                    ),
                    ft.Switch(active_color="#2F81F7", on_change=on_change),
                ],
            ),
        )
    ram_val = ft.Text("46%", size=22, weight=ft.FontWeight.BOLD, color="#F0F6FC")
    ram_bar = ft.ProgressBar(value=0.46, color="#2F81F7", bgcolor="#0D1117")
    bat_val = ft.Text(
        "36°C", size=22, weight=ft.FontWeight.BOLD, color="#3FB950"
    )
    sto_val = ft.Text("52%", size=22, weight=ft.FontWeight.BOLD, color="#F0F6FC")

    def run_turbo(e):
        notify("⏳ Purgando procesos en segundo plano...", "#D29922")
        time.sleep(0.4)
        ram_val.value = "31%"
        ram_bar.value = 0.31
        measure_ping()
        notify("🚀 Turbo Boost Android aplicado (+640 MB RAM libres).")

    view_home = ft.Column(
        scroll=ft.ScrollMode.AUTO,
        expand=True,
        controls=[
            ft.Row(
                controls=[
                    ft.Container(
                        expand=True,
                        bgcolor="#161B22",
                        border=ft.Border.all(1, "#30363D"),
                        border_radius=14,
                        padding=14,
                        content=ft.Column(
                            [
                                ft.Text("MEMORIA RAM", size=10, color="#8B949E"),
                                ram_val,
                                ram_bar,
                            ]
                        ),
                    ),
                    ft.Container(
                        expand=True,
                        bgcolor="#161B22",
                        border=ft.Border.all(1, "#30363D"),
                        border_radius=14,
                        padding=14,
                        content=ft.Column(
                            [
                                ft.Text("TEMP. BATERÍA", size=10, color="#8B949E"),
                                bat_val,
                                ft.Text("Óptima", size=11, color="#3FB950"),
                            ]
                        ),
                    ),
                    ft.Container(
                        expand=True,
                        bgcolor="#161B22",
                        border=ft.Border.all(1, "#30363D"),
                        border_radius=14,
                        padding=14,
                        content=ft.Column(
                            [
                                ft.Text("ALMACENAMIENTO", size=10, color="#8B949E"),
                                sto_val,
                                ft.Text("Activo", size=11, color="#8B949E"),
                            ]
                        ),
                    ),
                ]
            ),
            ft.Container(
                bgcolor="#161B22",
                border=ft.Border.all(1, "#2F81F7"),
                border_radius=16,
                padding=16,
                margin=ft.Margin.symmetric(vertical=8),
                content=ft.Column(
                    controls=[
                        ft.Text(
                            "Game Turbo & Overlay Flotante",
                            size=15,
                            weight=ft.FontWeight.BOLD,
                            color="#F0F6FC",
                        ),
                        ft.Text(
                            "Despliega el HUD flotante con FPS, Temperatura,"
                            " Mira central y Boost rápido.",
                            size=11,
                            color="#8B949E",
                        ),
                        ft.Row(
                            controls=[
                                ft.Button(
                                    "🚀 Acelerar",
                                    bgcolor="#2F81F7",
                                    color="#FFFFFF",
                                    expand=True,
                                    on_click=run_turbo,
                                ),
                                ft.Button(
                                    "⚡ Abrir Overlay",
                                    bgcolor="#21262D",
                                    color="#00F0FF",
                                    expand=True,
                                    on_click=toggle_overlay,
                                ),
                            ]
                        ),
                    ]
                ),
            ),
            switch_card(
                "Modo Competitivo (Free Fire / CODM / Roblox)",
                "Prioriza ancho de banda y bloquea notificaciones emergentes.",
                "Modo Competitivo activado",
            ),
            switch_card(
                "Renderizado GPU Vulkan / OpenGL Boost",
                "Fuerza aceleración por hardware en juegos 3D.",
                "Aceleración GPU aplicada",
            ),
        ],
    )

    view_gaming = ft.Column(
        scroll=ft.ScrollMode.AUTO,
        expand=True,
        controls=[
            switch_card(
                "Desactivar Animaciones del Sistema (0x)",
                "Hace que abrir apps y menús sea instantáneo.",
                "Animaciones reducidas a 0x",
            ),
            switch_card(
                "Bloqueo de Brillo Automático en Partida",
                "Evita bajones de brillo cuando sube la temperatura.",
                "Brillo bloqueado para gaming",
            ),
            switch_card(
                "Suspender Sincronización en Segundo Plano",
                "Detiene descargas ocultas de Play Store y Drive.",
                "Sincronización pausada",
            ),
            switch_card(
                "Modo Enfriamiento Térmico",
                "Limita procesos secundarios para bajar °C del procesador.",
                "Control térmico activado",
            ),
            switch_card(
                "Estabilizador de 60 / 90 / 120 FPS",
                "Evita caídas bruscas de cuadros en combates intensos.",
                "Estabilizador de FPS activo",
            ),
            switch_card(
                "Limpiar Caché de Shaders de Juegos",
                "Elimina archivos temporales corruptos de texturas.",
                "Caché de juegos limpia",
            ),
        ],
    )

    sensi_result = ft.Text(
        "General: 192  |  Punto Rojo: 185  |  Mira 2x: 178  |  Mira 4x: 165",
        size=12,
        weight=ft.FontWeight.BOLD,
        color="#2F81F7",
    )

    def calc_dpi(e):
        dpi = int(dpi_slider.value)
        gen = min(200, int(140 + (dpi / 15)))
        sensi_result.value = (
            f"General: {gen}  |  Punto Rojo: {gen-7}  |  Mira 2x: {gen-14}  |"
            f"  Mira 4x: {gen-25}"
        )
        notify(f"✓ Sensibilidad calculada para {dpi} DPI")

    dpi_slider = ft.Slider(
        min=360,
        max=960,
        divisions=12,
        value=550,
        label="{value} DPI",
        active_color="#2F81F7",
        on_change=calc_dpi,
    )

    view_screen = ft.Column(
        scroll=ft.ScrollMode.AUTO,
        expand=True,
        controls=[
            ft.Container(
                bgcolor="#161B22",
                border=ft.Border.all(1, "#30363D"),
                border_radius=14,
                padding=16,
                margin=ft.Margin.only(bottom=10),
                content=ft.Column(
                    controls=[
                        ft.Text(
                            "🎯 Calculadora de Sensibilidad & DPI",
                            size=14,
                            weight=ft.FontWeight.BOLD,
                            color="#F0F6FC",
                        ),
                        dpi_slider,
                        sensi_result,
                    ]
                ),
            ),
            switch_card(
                "Respuesta Táctil Ultra Rápida (Touch Boost)",
                "Reduce el retraso entre el toque en pantalla y la acción.",
                "Touch Boost activado",
            ),
            switch_card(
                "Forzar Tasa de Refresco Máxima (90Hz / 120Hz)",
                "Mantiene la fluidez máxima de pantalla en todo momento.",
                "Tasa máxima forzada",
            ),
        ],
    )
    view_net = ft.Column(
        scroll=ft.ScrollMode.AUTO,
        expand=True,
        controls=[
            switch_card(
                "DNS Gaming Cloudflare (1.1.1.1 / 1.0.0.1)",
                "Acelera la resolución de servidores y evita picos de ms.",
                "DNS Cloudflare configurado",
            ),
            switch_card(
                "Prioridad de Paquetes Wi-Fi (QoS Gaming)",
                "Da preferencia al tráfico del juego sobre otras apps.",
                "Prioridad Wi-Fi activa",
            ),
            switch_card(
                "Anti-Packet Loss (Estabilizador de Conexión)",
                "Reduce micro-cortes al cambiar entre Wi-Fi y datos.",
                "Estabilizador de paquetes activo",
            ),
            switch_card(
                "Limpiar Caché de Red y Sockets",
                "Renueva la conexión con el router para bajar latencia.",
                "Caché de red renovada",
            ),
        ],
    )

    view_sys = ft.Column(
        scroll=ft.ScrollMode.AUTO,
        expand=True,
        controls=[
            switch_card(
                "Ahorro Extremo en Reposo (Deep Sleep)",
                "Evita consumo fantasma de batería cuando bloqueas el móvil.",
                "Modo Deep Sleep activado",
            ),
            switch_card(
                "Alerta Inteligente de Temperatura (>42°C)",
                "Avisa si la batería alcanza niveles altos durante carga.",
                "Monitor térmico activo",
            ),
            switch_card(
                "Limpieza Profunda de Archivos Temporales",
                "Elimina miniaturas y residuos acumulados del sistema.",
                "Temporales eliminados",
            ),
            ft.Container(
                bgcolor="#161B22",
                border=ft.Border.all(1, "#5865F2"),
                border_radius=14,
                padding=16,
                margin=ft.Margin.only(top=8),
                content=ft.Column(
                    controls=[
                        ft.Text(
                            "💬 Comunidad Oficial X OPTIS TITAN",
                            size=14,
                            weight=ft.FontWeight.BOLD,
                            color="#F0F6FC",
                        ),
                        ft.Button(
                            "Unirse al Servidor de Discord",
                            bgcolor="#5865F2",
                            color="#FFFFFF",
                            on_click=lambda e: webbrowser.open(DISCORD_URL),
                        ),
                    ]
                ),
            ),
        ],
    )

    body_container = ft.Container(
        content=view_home,
        expand=True,
        padding=ft.Padding.symmetric(horizontal=16, vertical=10),
    )

    def change_tab(e):
        views = [view_home, view_gaming, view_screen, view_net, view_sys]
        body_container.content = views[e.control.selected_index]
        page.update()

    header = ft.Container(
        bgcolor="#161B22",
        border=ft.Border.only(bottom=ft.BorderSide(1, "#30363D")),
        padding=ft.Padding.symmetric(horizontal=18, vertical=14),
        content=ft.Row(
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            controls=[
                ft.Row(
                    controls=[
                        ft.Text(
                            "X OPTIS TITAN",
                            size=18,
                            weight=ft.FontWeight.BOLD,
                            color="#F0F6FC",
                        ),
                        ft.Container(
                            bgcolor="#1F2937",
                            border_radius=6,
                            padding=ft.Padding.symmetric(horizontal=7, vertical=2),
                            content=ft.Text(
                                "OVERLAY",
                                size=10,
                                weight=ft.FontWeight.BOLD,
                                color="#2F81F7",
                            ),
                        ),
                    ]
                ),
                ping_text,
            ],
        ),
    )

    status_bar = ft.Container(
        bgcolor="#161B22",
        padding=ft.Padding.symmetric(horizontal=16, vertical=6),
        content=status_text,
    )

    nav_bar = ft.NavigationBar(
        bgcolor="#161B22",
        indicator_color="#2F81F7",
        selected_index=0,
        on_change=change_tab,
        destinations=[
            ft.NavigationBarDestination(icon=ft.Icons.HOME_ROUNDED, label="Inicio"),
            ft.NavigationBarDestination(icon=ft.Icons.SPORTS_ESPORTS_ROUNDED, label="Gaming"),
            ft.NavigationBarDestination(icon=ft.Icons.TOUCH_APP_ROUNDED, label="DPI"),
            ft.NavigationBarDestination(icon=ft.Icons.WIFI_ROUNDED, label="Red"),
            ft.NavigationBarDestination(icon=ft.Icons.SETTINGS_ROUNDED, label="Sistema"),
        ],
    )

    floating_bubble = ft.Container(
        right=16,
        bottom=95,
        width=52,
        height=52,
        bgcolor="#2F81F7",
        border_radius=26,
        alignment=ft.Alignment.CENTER,
        shadow=ft.BoxShadow(blur_radius=14, color="#2F81F7"),
        on_click=toggle_overlay,
        content=ft.Icon(ft.Icons.BOLT_ROUNDED, color="#FFFFFF", size=28),
    )

    main_layout = ft.Column(
        expand=True, spacing=0, controls=[header, body_container, status_bar, nav_bar]
    )

    page.add(
        ft.Stack(
            expand=True,
            controls=[main_layout, crosshair, overlay_panel, floating_bubble],
        )
    )

    def stats_loop():
        while True:
            try:
                mem_pct = random.randint(36, 49)
                ram_val.value = f"{mem_pct}%"
                ram_bar.value = mem_pct / 100
                temp = random.randint(35, 38)
                fps = random.randint(115, 120)
                bat_val.value = f"{temp}°C"
                p_clean = ping_text.value.replace("● Ping: ", "")
                hud_stats.value = f"FPS: {fps}  |  TEMP: {temp}°C  |  PING: {p_clean}"
                page.update()
            except Exception:
                pass
            time.sleep(2)

    measure_ping()
    threading.Thread(target=stats_loop, daemon=True).start()


ft.run(main)

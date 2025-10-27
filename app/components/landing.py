"""Landing page component for Lacena AI Meal Planner."""

import reflex as rx


def hero_section() -> rx.Component:
    """Hero section with main value proposition."""
    return rx.el.section(
        rx.el.div(
            # Hero content
            rx.el.div(
                rx.el.div(
                    # Badge
                    rx.el.div(
                        rx.icon("sparkles", size=16, class_name="text-emerald-600 mr-2"),
                        rx.el.span(
                            "Planificación inteligente de comidas",
                            class_name="text-sm font-medium text-emerald-700",
                        ),
                        class_name="inline-flex items-center px-4 py-2 rounded-full bg-emerald-50 border border-emerald-200 mb-8",
                    ),
                    rx.el.h1(
                        "Planificá tus comidas",
                        rx.el.br(),
                        rx.el.span(
                            "sin el estrés de siempre",
                            class_name="text-transparent bg-clip-text bg-gradient-to-r from-emerald-600 to-emerald-700",
                        ),
                        class_name="text-5xl md:text-7xl font-bold text-slate-900 mb-6 leading-tight",
                    ),
                    rx.el.p(
                        "Tu asistente inteligente que te ayuda a planificar las comidas de la semana, "
                        "considerando las preferencias de toda la familia y generando la lista del súper automáticamente.",
                        class_name="text-xl md:text-2xl text-slate-600 mb-10 mx-auto max-w-3xl leading-relaxed",
                    ),
                    rx.el.div(
                        rx.link(
                            rx.el.button(
                                "Empezar gratis",
                                rx.el.span("→", class_name="ml-2 text-xl"),
                                class_name="bg-gradient-to-r from-orange-500 to-orange-600 hover:from-orange-600 hover:to-orange-700 text-white font-bold px-10 py-5 rounded-xl text-lg transition-all duration-200 shadow-xl hover:shadow-2xl transform hover:-translate-y-1",
                            ),
                            href="/chat",
                        ),
                        rx.el.p(
                            "Sin tarjeta de crédito • Configuración en 2 minutos",
                            class_name="text-sm text-slate-500 mt-4",
                        ),
                        class_name="flex flex-col items-center",
                    ),
                    # Social proof
                    rx.el.div(
                        rx.el.div(
                            rx.el.span("⭐⭐⭐⭐⭐", class_name="text-amber-400 text-sm"),
                            rx.el.p(
                                "Familias uruguayas ya están ahorrando tiempo y dinero",
                                class_name="text-sm text-slate-500 ml-2",
                            ),
                            class_name="flex items-center justify-center",
                        ),
                        class_name="mt-12",
                    ),
                    class_name="max-w-5xl mx-auto",
                ),
                class_name="text-center py-24 md:py-32",
            ),
            class_name="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8",
        ),
        class_name="relative bg-gradient-to-b from-white via-emerald-50/50 to-white overflow-hidden",
    )


def problem_section() -> rx.Component:
    """Section explaining the problem we solve."""
    return rx.el.section(
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    rx.el.span(
                        "EL PROBLEMA",
                        class_name="text-sm font-bold text-emerald-600 tracking-wider mb-4 block",
                    ),
                    rx.el.h2(
                        "¿Te suena familiar?",
                        class_name="text-4xl md:text-5xl font-bold text-slate-900 mb-4",
                    ),
                    rx.el.p(
                        "La planificación de comidas no debería ser una fuente de estrés diario",
                        class_name="text-xl text-slate-600 mb-16 max-w-2xl mx-auto",
                    ),
                    class_name="text-center",
                ),
                rx.el.div(
                    # Problem card 1
                    rx.el.div(
                        rx.el.div(
                            rx.el.div(
                                rx.icon("help-circle", size=48, class_name="text-slate-700"),
                                class_name="w-20 h-20 bg-slate-100 rounded-2xl flex items-center justify-center mb-6 mx-auto",
                            ),
                            rx.el.h3(
                                "\"¿Qué hago de comer hoy?\"",
                                class_name="text-2xl font-bold text-slate-900 mb-4",
                            ),
                            rx.el.p(
                                "Todos los días la misma pregunta. El estrés de decidir qué cocinar, "
                                "sin repetir y que le guste a todos.",
                                class_name="text-slate-600 leading-relaxed",
                            ),
                            class_name="text-center",
                        ),
                        class_name="bg-white p-10 rounded-2xl border border-slate-200 hover:border-emerald-300 hover:shadow-xl transition-all duration-300",
                    ),
                    # Problem card 2
                    rx.el.div(
                        rx.el.div(
                            rx.el.div(
                                rx.icon("shopping-cart", size=48, class_name="text-slate-700"),
                                class_name="w-20 h-20 bg-slate-100 rounded-2xl flex items-center justify-center mb-6 mx-auto",
                            ),
                            rx.el.h3(
                                "Compras desorganizadas",
                                class_name="text-2xl font-bold text-slate-900 mb-4",
                            ),
                            rx.el.p(
                                "Vas al súper sin lista, te olvidás cosas, comprás de más, "
                                "y terminás tirando comida.",
                                class_name="text-slate-600 leading-relaxed",
                            ),
                            class_name="text-center",
                        ),
                        class_name="bg-white p-10 rounded-2xl border border-slate-200 hover:border-emerald-300 hover:shadow-xl transition-all duration-300",
                    ),
                    # Problem card 3
                    rx.el.div(
                        rx.el.div(
                            rx.el.div(
                                rx.icon("users", size=48, class_name="text-slate-700"),
                                class_name="w-20 h-20 bg-slate-100 rounded-2xl flex items-center justify-center mb-6 mx-auto",
                            ),
                            rx.el.h3(
                                "Preferencias de todos",
                                class_name="text-2xl font-bold text-slate-900 mb-4",
                            ),
                            rx.el.p(
                                "Uno es alérgico, otro no come carne, la nena no le gusta la cebolla... "
                                "¿Cómo acordarse de todo?",
                                class_name="text-slate-600 leading-relaxed",
                            ),
                            class_name="text-center",
                        ),
                        class_name="bg-white p-10 rounded-2xl border border-slate-200 hover:border-emerald-300 hover:shadow-xl transition-all duration-300",
                    ),
                    class_name="grid grid-cols-1 md:grid-cols-3 gap-8",
                ),
                class_name="max-w-7xl mx-auto",
            ),
            class_name="px-4 sm:px-6 lg:px-8",
        ),
        class_name="py-24 bg-gradient-to-b from-white to-slate-50",
    )


def solution_section() -> rx.Component:
    """Section showing how Lacena solves the problem."""
    return rx.el.section(
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    rx.el.span(
                        "LA SOLUCIÓN",
                        class_name="text-sm font-bold text-emerald-600 tracking-wider mb-4 block",
                    ),
                    rx.el.h2(
                        "Lacena lo resuelve por vos",
                        class_name="text-4xl md:text-5xl font-bold text-slate-900 mb-4",
                    ),
                    rx.el.p(
                        "Conversá con Lacena como si fuera tu nutricionista personal. "
                        "Ella conoce a tu familia y te sugiere comidas que todos van a disfrutar.",
                        class_name="text-xl text-slate-600 mb-20 max-w-3xl mx-auto",
                    ),
                    class_name="text-center",
                ),
                rx.el.div(
                    # Feature 1
                    rx.el.div(
                        rx.el.div(
                            rx.el.div(
                                rx.icon("message-circle", size=40, class_name="text-emerald-700"),
                                class_name="w-20 h-20 bg-gradient-to-br from-emerald-100 to-emerald-200 rounded-2xl flex items-center justify-center mb-6 mx-auto",
                            ),
                            rx.el.h3(
                                "Conversación natural",
                                class_name="text-2xl font-bold text-slate-900 mb-4",
                            ),
                            rx.el.p(
                                "Hablá con Lacena en español como si fuera tu amiga. "
                                "\"Necesito ideas para la semana\" o \"Algo rápido para el martes\" "
                                "y ella te entiende perfectamente.",
                                class_name="text-slate-600 leading-relaxed",
                            ),
                            class_name="text-center",
                        ),
                        class_name="bg-white p-10 rounded-2xl border border-slate-200 hover:shadow-2xl transition-all duration-300",
                    ),
                    # Feature 2
                    rx.el.div(
                        rx.el.div(
                            rx.el.div(
                                rx.icon("users", size=40, class_name="text-blue-700"),
                                class_name="w-20 h-20 bg-gradient-to-br from-blue-100 to-blue-200 rounded-2xl flex items-center justify-center mb-6 mx-auto",
                            ),
                            rx.el.h3(
                                "Conoce a tu familia",
                                class_name="text-2xl font-bold text-slate-900 mb-4",
                            ),
                            rx.el.p(
                                "Guardá las alergias, preferencias y lo que no les gusta a cada uno. "
                                "Lacena lo tiene en cuenta en cada sugerencia que te hace.",
                                class_name="text-slate-600 leading-relaxed",
                            ),
                            class_name="text-center",
                        ),
                        class_name="bg-white p-10 rounded-2xl border border-slate-200 hover:shadow-2xl transition-all duration-300",
                    ),
                    # Feature 3
                    rx.el.div(
                        rx.el.div(
                            rx.el.div(
                                rx.icon("calendar-days", size=40, class_name="text-purple-700"),
                                class_name="w-20 h-20 bg-gradient-to-br from-purple-100 to-purple-200 rounded-2xl flex items-center justify-center mb-6 mx-auto",
                            ),
                            rx.el.h3(
                                "Planificación semanal",
                                class_name="text-2xl font-bold text-slate-900 mb-4",
                            ),
                            rx.el.p(
                                "Organizá toda la semana de una vez. Mirá tu calendario de comidas "
                                "y sabé exactamente qué vas a cocinar cada día.",
                                class_name="text-slate-600 leading-relaxed",
                            ),
                            class_name="text-center",
                        ),
                        class_name="bg-white p-10 rounded-2xl border border-slate-200 hover:shadow-2xl transition-all duration-300",
                    ),
                    # Feature 4
                    rx.el.div(
                        rx.el.div(
                            rx.el.div(
                                rx.icon("clipboard-list", size=40, class_name="text-orange-700"),
                                class_name="w-20 h-20 bg-gradient-to-br from-orange-100 to-orange-200 rounded-2xl flex items-center justify-center mb-6 mx-auto",
                            ),
                            rx.el.h3(
                                "Lista del súper automática",
                                class_name="text-2xl font-bold text-slate-900 mb-4",
                            ),
                            rx.el.p(
                                "Confirmás tu plan y Lacena genera la lista de compras. "
                                "Todo organizado por categoría y con las cantidades exactas.",
                                class_name="text-slate-600 leading-relaxed",
                            ),
                            class_name="text-center",
                        ),
                        class_name="bg-white p-10 rounded-2xl border border-slate-200 hover:shadow-2xl transition-all duration-300",
                    ),
                    class_name="grid grid-cols-1 md:grid-cols-2 gap-8",
                ),
                class_name="max-w-7xl mx-auto",
            ),
            class_name="px-4 sm:px-6 lg:px-8",
        ),
        class_name="py-24 bg-slate-50",
    )


def how_it_works_section() -> rx.Component:
    """Section explaining the workflow."""
    return rx.el.section(
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    rx.el.span(
                        "SIMPLE Y RÁPIDO",
                        class_name="text-sm font-bold text-emerald-600 tracking-wider mb-4 block",
                    ),
                    rx.el.h2(
                        "¿Cómo funciona?",
                        class_name="text-4xl md:text-5xl font-bold text-slate-900 mb-4",
                    ),
                    rx.el.p(
                        "En solo 3 pasos tenés tu semana organizada",
                        class_name="text-xl text-slate-600 mb-20",
                    ),
                    class_name="text-center",
                ),
                rx.el.div(
                    # Step 1
                    rx.el.div(
                        rx.el.div(
                            rx.el.div(
                                "1",
                                class_name="w-20 h-20 bg-gradient-to-br from-emerald-500 to-emerald-600 text-white rounded-2xl flex items-center justify-center text-3xl font-bold mb-8 mx-auto shadow-lg",
                            ),
                            rx.el.h3(
                                "Configurá tus datos",
                                class_name="text-2xl font-bold text-slate-900 mb-4 text-center",
                            ),
                            rx.el.p(
                                "Agregá los miembros de tu familia con sus preferencias, "
                                "alergias y lo que no les gusta. Lo hacés una sola vez.",
                                class_name="text-slate-600 text-center leading-relaxed min-h-[4rem]",
                            ),
                        ),
                        class_name="relative bg-white p-12 rounded-2xl border-2 border-slate-200 shadow-lg hover:shadow-xl transition-all duration-300 flex-1 max-w-sm",
                    ),
                    # Arrow
                    rx.el.div(
                        "→",
                        class_name="hidden md:block text-4xl text-emerald-400 font-light text-center self-center flex-shrink-0 px-2",
                    ),
                    # Step 2
                    rx.el.div(
                        rx.el.div(
                            rx.el.div(
                                "2",
                                class_name="w-20 h-20 bg-gradient-to-br from-emerald-500 to-emerald-600 text-white rounded-2xl flex items-center justify-center text-3xl font-bold mb-8 mx-auto shadow-lg",
                            ),
                            rx.el.h3(
                                "Conversá con Lacena",
                                class_name="text-2xl font-bold text-slate-900 mb-4 text-center",
                            ),
                            rx.el.p(
                                "Pedile ideas para la semana. \"Algo rápido para el lunes\", "
                                "\"Comidas saludables\" o \"Recetas con pollo\".",
                                class_name="text-slate-600 text-center leading-relaxed min-h-[4rem]",
                            ),
                        ),
                        class_name="relative bg-white p-12 rounded-2xl border-2 border-slate-200 shadow-lg hover:shadow-xl transition-all duration-300 flex-1 max-w-sm",
                    ),
                    # Arrow
                    rx.el.div(
                        "→",
                        class_name="hidden md:block text-4xl text-emerald-400 font-light text-center self-center flex-shrink-0 px-2",
                    ),
                    # Step 3
                    rx.el.div(
                        rx.el.div(
                            rx.el.div(
                                "3",
                                class_name="w-20 h-20 bg-gradient-to-br from-emerald-500 to-emerald-600 text-white rounded-2xl flex items-center justify-center text-3xl font-bold mb-8 mx-auto shadow-lg",
                            ),
                            rx.el.h3(
                                "Confirmá y comprá",
                                class_name="text-2xl font-bold text-slate-900 mb-4 text-center",
                            ),
                            rx.el.p(
                                "Revisá las recetas, confirmá tu plan semanal y Lacena te genera "
                                "la lista del súper. Andá a comprar con todo organizado.",
                                class_name="text-slate-600 text-center leading-relaxed min-h-[4rem]",
                            ),
                        ),
                        class_name="relative bg-white p-12 rounded-2xl border-2 border-slate-200 shadow-lg hover:shadow-xl transition-all duration-300 flex-1 max-w-sm",
                    ),
                    class_name="flex flex-col md:flex-row items-stretch justify-center gap-4 md:gap-3 max-w-7xl mx-auto",
                ),
            ),
            class_name="px-4 sm:px-6 lg:px-8",
        ),
        class_name="py-24 bg-white",
    )


def benefits_section() -> rx.Component:
    """Section highlighting key benefits."""
    return rx.el.section(
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    rx.el.span(
                        "BENEFICIOS",
                        class_name="text-sm font-bold text-emerald-600 tracking-wider mb-4 block",
                    ),
                    rx.el.h2(
                        "¿Por qué Lacena?",
                        class_name="text-4xl md:text-5xl font-bold text-slate-900 mb-20",
                    ),
                    class_name="text-center",
                ),
                # First row - 3 items
                rx.el.div(
                    # Benefit 1
                    rx.el.div(
                        rx.el.div(
                            rx.el.div(
                                rx.icon("clock", size=36, class_name="text-emerald-700"),
                                class_name="w-20 h-20 bg-gradient-to-br from-emerald-50 to-emerald-100 rounded-2xl flex items-center justify-center mb-6 mx-auto",
                            ),
                            rx.el.h3(
                                "Ahorrá tiempo",
                                class_name="text-xl font-bold text-slate-900 mb-3",
                            ),
                            rx.el.p(
                                "Lo que te llevaba horas ahora te lleva minutos. "
                                "Más tiempo para vos y tu familia.",
                                class_name="text-slate-600 leading-relaxed",
                            ),
                        ),
                        class_name="text-center p-8 bg-white rounded-2xl border border-slate-200 hover:shadow-lg transition-all duration-300",
                    ),
                    # Benefit 2
                    rx.el.div(
                        rx.el.div(
                            rx.el.div(
                                rx.icon("piggy-bank", size=36, class_name="text-emerald-700"),
                                class_name="w-20 h-20 bg-gradient-to-br from-emerald-50 to-emerald-100 rounded-2xl flex items-center justify-center mb-6 mx-auto",
                            ),
                            rx.el.h3(
                                "Ahorrá plata",
                                class_name="text-xl font-bold text-slate-900 mb-3",
                            ),
                            rx.el.p(
                                "Comprás solo lo que necesitás. Menos desperdicio, "
                                "menos comida que termina en la basura.",
                                class_name="text-slate-600 leading-relaxed",
                            ),
                        ),
                        class_name="text-center p-8 bg-white rounded-2xl border border-slate-200 hover:shadow-lg transition-all duration-300",
                    ),
                    # Benefit 3
                    rx.el.div(
                        rx.el.div(
                            rx.el.div(
                                rx.icon("smile", size=36, class_name="text-emerald-700"),
                                class_name="w-20 h-20 bg-gradient-to-br from-emerald-50 to-emerald-100 rounded-2xl flex items-center justify-center mb-6 mx-auto",
                            ),
                            rx.el.h3(
                                "Menos estrés",
                                class_name="text-xl font-bold text-slate-900 mb-3",
                            ),
                            rx.el.p(
                                "Olvidate de la ansiedad del \"¿qué hago de comer?\". "
                                "Ya tenés todo planificado.",
                                class_name="text-slate-600 leading-relaxed",
                            ),
                        ),
                        class_name="text-center p-8 bg-white rounded-2xl border border-slate-200 hover:shadow-lg transition-all duration-300",
                    ),
                    class_name="grid grid-cols-1 md:grid-cols-3 gap-8 max-w-6xl mx-auto mb-8",
                ),
                # Second row - 2 items centered
                rx.el.div(
                    # Benefit 4
                    rx.el.div(
                        rx.el.div(
                            rx.el.div(
                                rx.icon("apple", size=36, class_name="text-emerald-700"),
                                class_name="w-20 h-20 bg-gradient-to-br from-emerald-50 to-emerald-100 rounded-2xl flex items-center justify-center mb-6 mx-auto",
                            ),
                            rx.el.h3(
                                "Comé mejor",
                                class_name="text-xl font-bold text-slate-900 mb-3",
                            ),
                            rx.el.p(
                                "Comidas variadas y balanceadas. Lacena te ayuda a "
                                "comer más sano sin esfuerzo.",
                                class_name="text-slate-600 leading-relaxed",
                            ),
                        ),
                        class_name="text-center p-8 bg-white rounded-2xl border border-slate-200 hover:shadow-lg transition-all duration-300",
                    ),
                    # Benefit 5
                    rx.el.div(
                        rx.el.div(
                            rx.el.div(
                                rx.icon("heart", size=36, class_name="text-emerald-700"),
                                class_name="w-20 h-20 bg-gradient-to-br from-emerald-50 to-emerald-100 rounded-2xl flex items-center justify-center mb-6 mx-auto",
                            ),
                            rx.el.h3(
                                "Familia feliz",
                                class_name="text-xl font-bold text-slate-900 mb-3",
                            ),
                            rx.el.p(
                                "Todos comen lo que les gusta, respetando las "
                                "necesidades de cada uno.",
                                class_name="text-slate-600 leading-relaxed",
                            ),
                        ),
                        class_name="text-center p-8 bg-white rounded-2xl border border-slate-200 hover:shadow-lg transition-all duration-300",
                    ),
                    class_name="grid grid-cols-1 md:grid-cols-2 gap-8 max-w-4xl mx-auto",
                ),
            ),
            class_name="px-4 sm:px-6 lg:px-8",
        ),
        class_name="py-24 bg-gradient-to-b from-slate-50 to-white",
    )


def cta_section() -> rx.Component:
    """Final call-to-action section."""
    return rx.el.section(
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    rx.el.h2(
                        "Empezá a planificar hoy",
                        class_name="text-4xl md:text-6xl font-bold text-white mb-6 text-center",
                    ),
                    rx.el.p(
                        "Unite a las familias que ya están comiendo mejor, "
                        "ahorrando tiempo y reduciendo el estrés de las comidas.",
                        class_name="text-xl text-emerald-50 mb-12 text-center max-w-2xl mx-auto leading-relaxed",
                    ),
                    rx.el.div(
                        rx.link(
                            rx.el.button(
                                "Comenzar gratis",
                                rx.el.span("→", class_name="ml-2 text-xl"),
                                class_name="bg-white text-orange-600 hover:bg-orange-50 font-bold px-12 py-6 rounded-xl text-xl transition-all duration-200 shadow-2xl hover:shadow-3xl transform hover:-translate-y-1 hover:scale-105",
                            ),
                            href="/chat",
                        ),
                        rx.el.p(
                            "Sin tarjeta de crédito • Configuración en 2 minutos",
                            class_name="text-emerald-50 mt-6 text-base",
                        ),
                        class_name="flex flex-col items-center",
                    ),
                    class_name="relative z-10",
                ),
                class_name="text-center py-24 md:py-32",
            ),
            class_name="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8",
        ),
        class_name="relative bg-gradient-to-br from-emerald-600 via-emerald-700 to-teal-700 overflow-hidden",
    )


def footer() -> rx.Component:
    """Footer section."""
    return rx.el.footer(
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    rx.el.h3(
                        "🍽️ Lacena",
                        class_name="text-2xl font-bold text-slate-900 mb-3",
                    ),
                    rx.el.p(
                        "Tu asistente inteligente para planificar comidas.",
                        class_name="text-slate-600 text-sm",
                    ),
                    class_name="mb-8 md:mb-0",
                ),
                rx.el.div(
                    rx.el.p(
                        "Hecho con ❤️ en Uruguay",
                        class_name="text-slate-600 font-medium",
                    ),
                    rx.el.p(
                        "© 2025 Lacena. Todos los derechos reservados.",
                        class_name="text-slate-500 text-sm mt-2",
                    ),
                    class_name="text-center md:text-right",
                ),
                class_name="flex flex-col md:flex-row justify-between items-center",
            ),
            class_name="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-16 border-t border-slate-200",
        ),
        class_name="bg-white",
    )


def landing_page() -> rx.Component:
    """Complete landing page."""
    return rx.el.div(
        hero_section(),
        problem_section(),
        solution_section(),
        how_it_works_section(),
        benefits_section(),
        cta_section(),
        footer(),
        class_name="font-['Inter'] bg-white antialiased",
    )

# 🎰 Casino Real-Time Machine Alert System (Simulated)

## 📌 Descripción general

Este proyecto es una **simulación completa de un sistema de alertas en tiempo real para máquinas de juego (slots / yapas)**, pensado para casinos físicos.

El objetivo principal es **reducir el tiempo muerto de las máquinas fuera de servicio**, notificando automáticamente al personal técnico cuando ocurre un evento crítico, sin depender de que el cliente avise.

> ⚠️ **Importante:** Este proyecto es **100% simulado**, no interactúa con máquinas reales ni con protocolos propietarios. Está diseñado con fines **educativos, demostrativos y de portfolio técnico**.

---

## 🎯 Problema real

En muchos casinos:

* Las máquinas quedan fuera de servicio por errores simples (puerta abierta, sin papel, sin tinta, atascos, etc.).
* El personal **no recibe avisos automáticos**.
* El cliente debe levantarse y buscar a un empleado.
* Algunas máquinas quedan **horas fuera de servicio** sin que nadie lo note.

### Impacto directo

* Pérdida de ingresos por tiempo muerto.
* Mala experiencia del jugador.
* Operación reactiva en lugar de proactiva.

---

## 💡 Solución propuesta

Un **sistema de alertas en tiempo real** que:

1. Recibe eventos de error desde las máquinas (simuladas).
2. Clasifica los eventos según severidad.
3. Envía notificaciones inmediatas al personal disponible.
4. Permite confirmar la atención del evento.
5. Registra métricas operativas.

La solución **no modifica** las máquinas ni el juego, solo **consume eventos** y mejora la respuesta operativa.

---

## 🧱 Arquitectura del sistema (simulada)

```
Simulador de Máquinas
        ↓
Backend de Eventos (API)
        ↓
Sistema de Mensajería (MQTT / WebSocket)
        ↓
Dispositivo del Empleado (ESP32 o simulador)
```

---

## 🧪 Simulación

Dado que no se utilizan máquinas reales:

* Un **simulador de slots** genera eventos aleatorios o programados.
* Cada evento representa una condición real de una máquina.
* El flujo de datos replica el funcionamiento de un casino real.

Ejemplo de evento:

```json
{
  "machine_id": 245,
  "zone": "Sala A",
  "event": "PRINTER_NO_PAPER",
  "severity": "CRITICAL",
  "timestamp": "2026-02-10T14:23:01"
}
```

---

## 🚦 Clasificación de eventos

### 🔴 Críticos (máquina fuera de servicio)

* PRINTER_NO_PAPER
* DOOR_OPEN
* HOPPER_EMPTY
* BILL_ACCEPTOR_JAM

➡️ Requieren atención inmediata.

### 🟡 Advertencias

* LOW_PAPER
* LOW_INK

➡️ Permiten mantenimiento preventivo.

### 🟢 Informativos

* MACHINE_BACK_IN_SERVICE
* MAINTENANCE_COMPLETED

---

## 📟 Dispositivo del personal (concepto)

El sistema está pensado para funcionar con:

* Dispositivos dedicados tipo **pager** (ej. ESP32).
* Aplicación móvil.
* Terminales web.

### Funcionalidades:

* Aviso sonoro / visual.
* Identificación de máquina y zona.
* Prioridad del evento.
* Confirmación de atención.

Ejemplo de visualización:

```
🔴 MÁQUINA 245
SIN PAPEL
Sala A
```

---

## 📊 Métricas operativas

El backend registra información clave:

* Tiempo de respuesta por evento.
* Eventos por tipo.
* Máquinas con más fallas.
* Rendimiento por turno.

Estas métricas permiten:

* Optimizar recursos.
* Detectar problemas recurrentes.
* Justificar mejoras operativas.

---

## 🛠️ Tecnologías utilizadas (propuestas)

* **Backend:** Python (FastAPI / Flask)
* **Mensajería:** MQTT / WebSockets
* **Simulación:** Python
* **Dispositivos:** ESP32 (Arduino / PlatformIO)
* **Base de datos:** SQLite / CSV

---

## 📁 Estructura del repositorio (planificada)

```
casino-alert-system/
├── simulator/        # Generador de eventos de máquinas
├── backend/          # API y lógica de negocio
├── device/           # Código ESP32 o simulador
├── dashboard/        # Métricas y estadísticas
└── README.md
```

---

## ⚖️ Consideraciones legales y éticas

* No se utilizan protocolos reales de fabricantes.
* No se intercepta ni modifica hardware real.
* No se simula lógica de juego ni apuestas.
* Proyecto orientado exclusivamente a **optimización operativa**.

---

## 🎓 Objetivo del proyecto

Este proyecto fue creado para:

* Demostrar capacidades en **arquitectura de sistemas**, **backend**, **IoT** y **operaciones en tiempo real**.
* Servir como **portfolio técnico**.
* Explorar mejoras reales aplicables a la industria del entretenimiento.

---

## 🚀 Estado del proyecto

🟡 En desarrollo (fase de diseño y simulación).

Las siguientes etapas incluyen:

* Implementación del simulador.
* Desarrollo del backend.
* Integración con dispositivos.

---

## 👤 Autor

Proyecto desarrollado con enfoque en **electrónica, software y mejora operativa de sistemas reales**.

---

## 📌 Nota final

> "Una máquina fuera de servicio no es un problema técnico, es un problema de información."

Este proyecto busca demostrar cómo una **mejor circulación de la información** puede traducirse directamente en **más eficiencia, mejor experiencia del cliente y mayor rentabilidad**.

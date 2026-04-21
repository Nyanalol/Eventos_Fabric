# Arquitectura — PoC Real-Time Analytics (Microsoft Fabric)

```mermaid
flowchart LR
    PY["<img src='icons/python.jpg' width='25' /><br/>Python<br/>send_events.py"]

    ES["<img src='icons/eventstream.png' width='25' /><br/>Eventstream<br/>poc_rt_eventstream"]

    LH["<img src='icons/lakehouse.png' width='25' /><br/>Lakehouse<br/>poc_rt_lakehouse"]

    subgraph EH["Eventhouse · poc_rt_eventhouse"]
        KQL["<img src='icons/kql_database.png' width='25' /><br/>KQL Database<br/>poc_rt_kql_db"]
    end

    KQLQ["<img src='icons/kql_script.png' width='25' /><br/>KQL Query<br/>(limpieza de datos)"]

    QS["<img src='icons/kql_queryset.png' width='25' /><br/>KQL Queryset<br/>poc_rt_queryset"]

    SM["<img src='icons/semantic_model.png' width='25' /><br/>Modelo Semántico<br/>rt_poc_report"]

    PBI["<img src='icons/power_bi.png' width='25' /><br/>Power BI Report<br/>rt_poc_report"]

    RTD["<img src='icons/real_time_dashboard.png' width='25' /><br/>Real-Time Dashboard<br/>rt_poc_dashboard"]

    PY      -->|"eventos JSON<br/>(Azure Event Hubs protocol)"| ES
    ES      -->|"persistencia"| LH
    ES      -->|"streaming"| KQL
    KQL     --> KQLQ
    KQL     --> QS
    KQLQ    --> SM
    SM      --> PBI
    QS      --> RTD
```

## Componentes

| Componente | Nombre | Tipo |
|---|---|---|
| Generador | `send_events.py` | Python (este proyecto) |
| Ingesta | `poc_rt_eventstream` | Fabric Eventstream |
| Almacén histórico | `poc_rt_lakehouse` | Fabric Lakehouse |
| Contenedor analítico | `poc_rt_eventhouse` | Fabric Eventhouse |
| Base de datos analítica | `poc_rt_kql_db` | KQL Database |
| Exploración ad-hoc | `poc_rt_queryset` | KQL Queryset |
| Modelo de datos | `rt_poc_report` | Semantic Model |
| Informe | `rt_poc_report` | Power BI Report |
| Panel en tiempo real | `rt_poc_dashboard` | Real-Time Dashboard |

## Flujo de datos

1. **Python** genera eventos sintéticos y los publica en el Eventstream usando el protocolo Azure Event Hubs.
2. **Eventstream** ramifica la ingesta en dos salidas simultáneas:
   - **Lakehouse** — persistencia de los eventos en crudo para análisis histórico.
   - **KQL Database** — ingesta en streaming para consultas en tiempo real.
3. Desde **KQL Database** se bifurca:
   - Una **KQL Query** limpia y transforma los datos → **Modelo Semántico** → **Power BI Report**.
   - Un **KQL Queryset** alimenta el **Real-Time Dashboard**.

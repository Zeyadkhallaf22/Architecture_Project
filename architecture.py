"""Maps each architecture component to a package, a module, or a service.

Packages are folders. Modules are single files inside a package.
Services are separate processes, each with its own port, on this PC.
"""

from __future__ import annotations

# component, kind, location
COMPONENTS: list[tuple[str, str, str]] = [
    ("Presentation", "package", "presentation"),
    ("Dashboard frontend", "package", "presentation/frontend"),
    ("Business logic", "package", "business_logic"),
    ("Application and access", "package", "business_logic/access"),
    ("Sign-in", "module", "business_logic/access/auth.py"),
    ("Control gate", "module", "business_logic/access/control_gate.py"),
    ("Data access", "package", "data_access"),
    ("SQL connection", "module", "data_access/sql_server.py"),
    ("Database catalog", "package", "database"),
    ("DataCenterKPI catalog", "module", "database/catalog.py"),
    ("Event producer", "package", "eda/producer"),
    ("IT dataset adapter", "module", "eda/producer/it_dataset.py"),
    ("Event broker", "package", "eda/broker"),
    ("Event hub", "module", "eda/broker/hub.py"),
    ("RabbitMQ broker", "module", "eda/broker/rabbit.py"),
    ("Replay label", "module", "eda/broker/schema.py"),
    ("Event consumer", "package", "eda/consumer"),
    ("Detection modules", "package", "eda/consumer"),
    ("Investigation", "package", "investigation"),
    ("Read-only assistant", "service", "investigation/assistant.py"),
    ("Dashboard", "service", "presentation/dashboard.py"),
    ("Face recognition", "service", "business_logic/access/face_service.py"),
    ("Gesture navigation", "service", "SCADAPROJECT/vision_web.py"),
]

# package folder -> dotted import names it must not use
FORBIDDEN_IMPORTS: dict[str, set[str]] = {
    "eda/broker": {"business_logic", "access", "eda.producer", "ingestion"},
    "business_logic": {"eda", "evidence", "ingestion"},
    "eda/producer": {"business_logic", "access", "eda.consumer", "intelligence"},
    "eda/consumer": {"business_logic", "access"},
    "investigation": {"business_logic", "access"},
}

READ_ONLY_SERVICES = (
    "investigation/assistant.py",
    "SCADAPROJECT/vision_web.py",
)
CONTROL_PATHS = ("/api/toggle", "/api/stress", "/api/reset")

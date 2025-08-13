"""Initialize all models for SQLAlchemy"""

# User and department models
from backend.models.users import User
from backend.models.roles import Role
from backend.models.department import Department

# Chemical inventory
from backend.models.chemical_inventory import ChemicalInventoryLog
from backend.models.chemical_inventory_history import ChemicalInventoryHistory

# Reagents
from backend.models.reagents import (
    MMReagents, MMReagentsHistory,
    PbReagents, PbReagentsHistory,
    TCLPReagents, TCLPReagentsHistory,
    MercuryReagentsLog, MercuryReagentsLogHistory,
    ICPOESHNO3ICV, ICPOESHNO3ICVHistory,
    ICPOESTCLPICV, ICPOESTCLPICVHistory
)

# Standards
from backend.models.standards import (
    MMStandards, MMStandardsHistory,
    FlameAAStandards, FlameAAStandardsHistory,
    MercuryStandardsPrepLog, MercuryStandardsPrepLogHistory
)

# Equipment and infrastructure
from backend.models.equipment import (
    Equipment, PipetteLog, BalanceLog,
    WaterConductivityTests, WaterAccessPoint
)

# Maintenance
from backend.models.maintenance import (
    ICPOESMaintenance,  # ✅ Newly added
    ICPOESMaintenanceLog, ICPOESMaintenanceHistory,
    MaintenanceType, MaintenanceStatus
)

# Export all models for easy import
__all__ = [
    # User and department models
    "User", "Role", "Department",

    # Chemical inventory models
    "ChemicalInventoryLog", "ChemicalInventoryHistory",

    # Reagents models
    "MMReagents", "MMReagentsHistory",
    "PbReagents", "PbReagentsHistory",
    "TCLPReagents", "TCLPReagentsHistory",
    "MercuryReagentsLog", "MercuryReagentsLogHistory",
    "ICPOESHNO3ICV", "ICPOESHNO3ICVHistory",
    "ICPOESTCLPICV", "ICPOESTCLPICVHistory",

    # Standards models
    "MMStandards", "MMStandardsHistory",
    "FlameAAStandards", "FlameAAStandardsHistory",
    "MercuryStandardsPrepLog", "MercuryStandardsPrepLogHistory",

    # Equipment models
    "Equipment", "PipetteLog", "BalanceLog",
    "WaterConductivityTests", "WaterAccessPoint",

    # Maintenance models
    "ICPOESMaintenance",  # ✅ Newly added
    "ICPOESMaintenanceLog", "ICPOESMaintenanceHistory",
    "MaintenanceType", "MaintenanceStatus"
]
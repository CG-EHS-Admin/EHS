# Import routers to make them available through the package
from backend.routes.auth import router as auth_router
from backend.routes.dashboard import router as dashboard_router
from backend.routes.chemical import router as chemical_router
from backend.routes.reagent import router as reagent_router
from backend.routes.standard import router as standard_router
from backend.routes.equipment import router as equipment_router
from backend.routes.maintenance import router as maintenance_router
from backend.routes.analytics import router as analytics_router
from backend.routes.waste import router as waste_router

# Export all routers for easy importing
auth = auth_router
dashboard = dashboard_router
chemical = chemical_router
reagent = reagent_router
standard = standard_router
equipment = equipment_router
maintenance = maintenance_router
analytics = analytics_router
waste = waste_router

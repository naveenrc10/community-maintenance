from sqlalchemy.orm import Session

from app.models.MaintenanceConfiguration_model import     MaintenanceConfiguration

class MaintenanceConfigurationRepository:

    def __init__(
        self,
        db: Session
    ):
        self.db = db

    def create(
        self,
        configuration: MaintenanceConfiguration
    ) -> MaintenanceConfiguration:

        self.db.add(configuration)

        self.db.commit()

        self.db.refresh(configuration)

        return configuration

    def get_by_id(
        self,
        configuration_id: int
    ) -> MaintenanceConfiguration | None:

        return self.db.get(
            MaintenanceConfiguration,
            configuration_id
        )

    def get_active_by_society(
        self,
        society_id: int
    ) -> MaintenanceConfiguration | None:

        return (
            self.db.query(
                MaintenanceConfiguration
            )
            .filter(
                MaintenanceConfiguration.society_id
                == society_id,
                MaintenanceConfiguration.active
                == True
            )
            .first()
        )

    def get_all(self):
        return (
            self.db.query(
                MaintenanceConfiguration
            )
            .all()
        )

    def update(
        self,
        configuration:
        MaintenanceConfiguration
    ) -> MaintenanceConfiguration:

        self.db.commit()

        self.db.refresh(configuration)

        return configuration
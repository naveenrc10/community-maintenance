from sqlalchemy.orm import Session

from app.models.MaintenanceConfiguration_model import (
    MaintenanceConfiguration
)

from app.repositories.society_repository import (
    SocietyRepository
)

from app.repositories.maintenance_configuration_repository import (
    MaintenanceConfigurationRepository
)

from app.schemas.maintenance_configuration import (
    MaintenanceConfigurationCreate
)


class MaintenanceConfigurationService:

    def __init__(
        self,
        db: Session
    ):
        self.repository = (
            MaintenanceConfigurationRepository(db)
        )

        self.society_repository = (
            SocietyRepository(db)
        )

    def create_configuration(
        self,
        configuration_data:
        MaintenanceConfigurationCreate
    ) -> MaintenanceConfiguration:

        society = (
            self.society_repository.get_by_id(
                configuration_data.society_id
            )
        )

        if society is None:
            raise ValueError(
                "Society not found"
            )

        active_configuration = (
            self.repository.get_active_by_society(
                configuration_data.society_id
            )
        )

        if active_configuration:
            raise ValueError(
                "Active maintenance configuration already exists"
            )

        configuration = (
            MaintenanceConfiguration(
                society_id=
                configuration_data.society_id,

                maintenance_type=
                configuration_data.maintenance_type,

                rate_per_sqft=
                configuration_data.rate_per_sqft,

                fixed_amount=
                configuration_data.fixed_amount,

                effective_from=
                configuration_data.effective_from,

                active=
                configuration_data.active
            )
        )

        return self.repository.create(
            configuration
        )

    def get_configuration(
        self,
        configuration_id: int
    ) -> MaintenanceConfiguration:

        configuration = (
            self.repository.get_by_id(
                configuration_id
            )
        )

        if configuration is None:
            raise ValueError(
                "Configuration not found"
            )

        return configuration
from app.models.society_model import Society

class SocietyRepository:
    
    def create(
        self,
        session,
        name:str,
        address:str
    ):
        society = Society(
            name=name,
            address=address
        )
        session.add(society)
        session.commit()
        session.refresh(society)
        return society
    
    def get_all(
        self,
        session
        ):
        return session.query(Society).all()
from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError
from fastapi import HTTPException, status

# schema of the sender profile
from modules.sender_profile.schemas.sender_schema import CreateSenderSchema
from modules.sender_profile.models.sender_model import Sender
from modules.users.models.user_models import User




class SenderService:
    @staticmethod
    def create_sender_profile(input_data: CreateSenderSchema, db: Session, user_id: int) -> Sender:
        # Check if the sender profile 
        existing_sender_profile = db.query(Sender).filter_by(user_id=user_id).first()
        # CHECK SENDER PROFILE
        if existing_sender_profile:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Sender profile already exists for this user."
            )

        # Create new sender profile
        new_sender_profile = Sender(
            user_id                             = user_id,
            country                             = input_data.country,
            is_company                          = input_data.is_company,  
            phone_number                        = input_data.phone_number,                      
            company_name                        = input_data.company_name,       
            company_registration_number         = input_data.company_registration_number,
            vat_number                          = input_data.vat_number,
            company_address                     = input_data.company_address,
            postal_code_company                 = input_data.postal_code_company,
            city                                = input_data.city,
            country_of_registration             = input_data.country_of_registration,
        )
        try:
            db.add(new_sender_profile)
            db.commit()
            db.refresh(new_sender_profile)
            return new_sender_profile
        except SQLAlchemyError as e:
            db.rollback()
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"Database error: {str(e)}"
            )



    # get sender profile data by user id
    @staticmethod
    def get_sender_profile_by_userid(user_id: int, db: Session) -> any:
        user_profile = db.query(User).filter_by(id=user_id).first()
        if not user_profile:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found."
            )
        
        sender_profile = db.query(Sender).filter_by(user_id=user_id).first()
        if not sender_profile:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Sender profile not found for this user."
            )
        
        sender_profile_data = {
            **sender_profile.__dict__,
            'user_profile' : {
                "email": user_profile.email,
                'full_name': user_profile.full_name
            }
        }

        return sender_profile_data

        

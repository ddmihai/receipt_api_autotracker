from fastapi import APIRouter, Depends
from modules.auth.helpers.login_guard import login_guard
from modules.sender_profile.schemas.sender_schema import CreateSenderSchema
from modules.sender_profile.services.sender_services import SenderService
from config.connection import get_db

sender_router = APIRouter()






@sender_router.post("/create_sender_profile", response_model=CreateSenderSchema, status_code=201)
async def create_sender_profile(input_data: CreateSenderSchema, db=Depends(get_db), token: dict = Depends(login_guard)):
    user_id = int(token['sub'])  
    return SenderService.create_sender_profile(input_data, db, user_id)


@sender_router.get("/get_sender_profile")
async def get_sender_profile(db=Depends(get_db), token: dict = Depends(login_guard)):
    user_id = int(token['sub'])
    return SenderService.get_sender_profile_by_userid(user_id, db)

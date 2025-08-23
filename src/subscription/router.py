from fastapi import APIRouter, HTTPException, Query
from subscription.schemas import CreateSubscriptionRequest, GetSubscriptionRequest, SubscriptionResponse
from subscription.usecase import SubscriptionUsecase
import exceptions.exceptions as exc

router = APIRouter(prefix="/subscription", tags=["Subscription"])

@router.post("", response_model=SubscriptionResponse)
async def create_subscription(request: CreateSubscriptionRequest) -> SubscriptionResponse:
    try:
        res = await SubscriptionUsecase.update_subscription_router(request)
    except exc.BaseVPNException as e:
        raise HTTPException(e.status_code, e.message)
    return res

@router.get("", response_model=SubscriptionResponse)
async def get_subscription(telegram_id: int = Query(...)) -> SubscriptionResponse:
    try:
        request = GetSubscriptionRequest(telegram_id=telegram_id)
        res = await SubscriptionUsecase.get_subscription_router(request)
    except exc.BaseVPNException as e:
        raise HTTPException(e.status_code, e.message)
    return res
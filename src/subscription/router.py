from fastapi import APIRouter, HTTPException
from subscription.schemas import CreateSubscriptionRequest, GetSubscriptionRequest, SubscriptionResponse
from subscription.usecase import SubscriptionUsecase
import exceptions.exceptions as exc

router = APIRouter(prefix="/subscription",
                   tags=["Subscription"])


@router.post("")
async def create_subscription(request: CreateSubscriptionRequest) -> SubscriptionResponse:
    try:
        res = await SubscriptionUsecase.update_subscription_router(request)
    except exc.BaseVPNException as e:
        raise HTTPException(e.status_code, e.message)
    return res

@router.get("")
async def get_subscription(request: GetSubscriptionRequest):
    try:
        res = await SubscriptionUsecase.get_subscription_router(request)
    except exc.BaseVPNException as e:
        raise HTTPException(e.status_code, e.message)
    return res

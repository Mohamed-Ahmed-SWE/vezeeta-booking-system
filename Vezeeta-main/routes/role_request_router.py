from beanie import PydanticObjectId as ObjectId
from fastapi import APIRouter, Depends

from core.exceptions import ConflictException, NotFoundException
from core.security import RoleChecker
from models.role_request import RoleRequest
from models.user import UserModel
from schemas.role_request import RoleRequestResponseSchema, RoleRequestSchema
from services.appointments import names_by_id
from services.doctors import promote_to_doctor

router = APIRouter()
admin_only = [Depends(RoleChecker(["admin"]))]


async def existing_request(request_id: ObjectId) -> RoleRequest:
    request = await RoleRequest.get(request_id)
    if request is None:
        raise NotFoundException("Request")
    return request


@router.post("", response_model=RoleRequest)
async def make_request(
    data: RoleRequestSchema,
    patient: UserModel = Depends(RoleChecker(["patient"])),
):
    if await RoleRequest.find_one(RoleRequest.requester_id == patient.id):
        raise ConflictException("You already have a request waiting for review")
    return await RoleRequest(**data.model_dump(), requester_id=patient.id).insert()


@router.get(
    "", response_model=list[RoleRequestResponseSchema], dependencies=admin_only
)
async def get_all_requests():
    requests = await RoleRequest.find().to_list()
    names = await names_by_id([item.requester_id for item in requests])
    return [
        RoleRequestResponseSchema(
            **item.model_dump(), requester_name=names[item.requester_id]
        )
        for item in requests
        if item.requester_id in names
    ]


@router.put(
    "/approve/{request_id}", response_model=dict, dependencies=admin_only
)
async def approve_request(request: RoleRequest = Depends(existing_request)):
    user = await UserModel.get(request.requester_id)
    if not user:
        raise NotFoundException("User")
    await promote_to_doctor(user, request.doctor_data)
    await request.delete()
    return {"message": "Request approved"}


@router.put("/deny/{request_id}", response_model=dict, dependencies=admin_only)
async def deny_request(request: RoleRequest = Depends(existing_request)):
    await request.delete()
    return {"message": "Request denied"}

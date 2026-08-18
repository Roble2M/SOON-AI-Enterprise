from fastapi import APIRouter, HTTPException


class BaseAPI:
    """
    Enterprise Base API
    """

    def __init__(self, service):
        self.router = APIRouter()
        self.service = service

        self.router.add_api_route(
            "/",
            self.list_items,
            methods=["GET"],
        )

        self.router.add_api_route(
            "/count",
            self.count_items,
            methods=["GET"],
        )

        self.router.add_api_route(
            "/{item_id}",
            self.get_item,
            methods=["GET"],
        )

    async def list_items(self):
        return self.service.list()

    async def count_items(self):
        return {
            "count": self.service.count()
        }

    async def get_item(self, item_id: str):

        item = self.service.get_by_id(item_id)

        if item is None:
            raise HTTPException(
                status_code=404,
                detail="Item not found",
            )

        return item
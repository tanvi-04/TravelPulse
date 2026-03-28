import boto3
from boto3.dynamodb.conditions import Key
from app.config import get_settings
from typing import Optional, Dict, Any

settings = get_settings()


def get_dynamodb_resource():
    kwargs = {"region_name": settings.aws_region}
    if settings.dynamodb_endpoint_url:
        kwargs["endpoint_url"] = settings.dynamodb_endpoint_url
    if settings.aws_access_key_id:
        kwargs["aws_access_key_id"] = settings.aws_access_key_id
        kwargs["aws_secret_access_key"] = settings.aws_secret_access_key
    return boto3.resource("dynamodb", **kwargs)


def get_pricing_table():
    dynamodb = get_dynamodb_resource()
    return dynamodb.Table(settings.dynamodb_pricing_table)


class PricingRepository:
    def __init__(self):
        self.table = get_pricing_table()

    def get_price(self, route_key: str, date: str) -> Optional[Dict[str, Any]]:
        response = self.table.get_item(
            Key={"route_key": route_key, "travel_date": date}
        )
        return response.get("Item")

    def put_price(self, item: Dict[str, Any]) -> None:
        self.table.put_item(Item=item)

    def query_prices_by_route(self, route_key: str) -> list:
        response = self.table.query(
            KeyConditionExpression=Key("route_key").eq(route_key)
        )
        return response.get("Items", [])

    def batch_write_prices(self, items: list) -> None:
        # batch_writer handles chunking into 25-item requests automatically
        with self.table.batch_writer() as batch:
            for item in items:
                batch.put_item(Item=item)

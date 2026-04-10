import json
import boto3
from decimal import Decimal
from datetime import datetime

client = boto3.client('dynamodb')
dynamodb = boto3.resource("dynamodb")
table = dynamodb.Table('ProductItems')
tableName = 'ProductItems'
table2 = dynamodb.Table('OrdersByDateTable')

def lambda_handler(event, context):
    print("here is event: ", event)
    body = {}
    statusCode = 200
    headers = {
        "Content-Type": "application/json"
    }

    try:
        body = table.get_item(
            Key={'id': event['pathParameters']['id']})
        body = body["Item"]
        # Can now use body[''] to find each value
        currentinventory = body['inventory']
        print("currentinventory: ", currentinventory)
        if currentinventory > 0:
            newinventory = currentinventory - 1
            table.put_item(
                Item={'price': body['price'], 'id': body['id'], 'name': body['name'], 'inventory': newinventory, 'imgurl': body['imgurl'], 'promotion': body['promotion']}
            )
            #new_order_id = 1
            #print("new_order_id: ", new_order_id)
            ordertime = datetime.now()
            ordertime = ordertime.strftime("%c")
            print(ordertime)
            
            table2.put_item(
                Item={'datetime': ordertime, 'price': body['price'], 'item_id': body['id'], 'name': body['name']}
            )
            responseBody = [
                {'price': float(body['price']), 'name': body['name']}]
        else:
            responseBody = body["name"] + " is out of stock"
        body = responseBody
    except KeyError:
        statusCode = 400
        body = 'Unsupported route: ' + event['routeKey']
    body = json.dumps(body)
    res = {
        "statusCode": statusCode,
        "headers": {
            "Content-Type": "application/json"
        },
        "body": body
    }
    return res

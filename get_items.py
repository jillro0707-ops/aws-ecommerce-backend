import json
import boto3
from decimal import Decimal

client = boto3.client('dynamodb')
dynamodb = boto3.resource("dynamodb")
table = dynamodb.Table('ProductItems')
tableName = 'ProductItems'

def lambda_handler(event, context):
    print(event)
    body = {}
    statusCode = 200
    headers = {
        "Content-Type": "application/json"
    }

    try:
        if event['routeKey'] == "DELETE /items/{id}":
            table.delete_item(
                Key={'id': event['pathParameters']['id']})
            body = 'Deleted item ' + event['pathParameters']['id']
        elif event['routeKey'] == "GET /items/{id}":
            body = table.get_item(
                Key={'id': event['pathParameters']['id']})
            body = body["Item"]
            responseBody = [
                {'price': float(body['price']), 'id': body['id'], 'name': body['name']}]
            body = responseBody

        # Main purpose for this Lambda function and project
        elif event['routeKey'] == "GET /items":
            body = table.scan()
            body = body["Items"]
            print("ITEMS----")
            print(body)
            responseBody = []

            # Default promotion message
            promotionmsg = "All our products are the best!"
            for items in body:
                print("Price before formatting: ", items['price'])
                formattedprice = items['price'] / 100
                print("Price after formatting: ", formattedprice)
                responseItems = [
                    {'id': items['id'], 'name': items['name'], 'price': float(formattedprice), 'inventory': float(items['inventory']), 'imgurl': items['imgurl']}]
                responseBody.append(responseItems)

                # If the item is set to be on promotion (Set using DynamoDB)
                if items['promotion'] == 'yes':
                    print("if condition satisfied")
                    # Change the default promotion message to a message specifying the product
                    promotionmsg = "Try " + items['name'] + ", for the perfect gaming experience!"
            responseBody.append(promotionmsg) # Add the promotion message to the end of the items
            body = responseBody
        elif event['routeKey'] == "PUT /items":
            requestJSON = json.loads(event['body'])
            table.put_item(
                Item={
                    'id': requestJSON['id'],
                    'price': Decimal(str(requestJSON['price'])),
                    'name': requestJSON['name']
                })
            body = 'Put item ' + requestJSON['id']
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

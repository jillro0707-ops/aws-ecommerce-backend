import json
import boto3

print('Loading function')

def lambda_handler(event, context):
    #print("Received event: " + json.dumps(event, indent=2))
    for record in event['Records']:
        print(record['eventID'])
        print(record['eventName'])
        print("DynamoDB Record: " + json.dumps(record['dynamodb'], indent=2))
    
    sqs = boto3.client('sqs')
    # No message deduplication ID since content-based deduplication is enabled
    # The contents will be the basis of the ID
    sqs.send_message(
        QueueUrl = 'https://sqs.us-east-1.amazonaws.com/607484411467/TransactionQueue.fifo',
        MessageGroupId = "ordersid",
        MessageBody = json.dumps(record['dynamodb'], indent=2)
    )

    return 'Successfully processed {} records.'.format(len(event['Records']))

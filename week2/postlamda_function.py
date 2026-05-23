import json
import os
import boto3
import uuid
from datetime import datetime

dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table(os.environ['TABLE_NAME'])

def handler(event, context):
    try:
        # event.body comes as a STRING — you must parse it
        body = json.loads(event['body'])

        task = {
            'id': str(uuid.uuid4()),       # generate unique ID
            'title': body['title'],
            'done': False,
            'createdAt': datetime.utcnow().isoformat()
        }

        table.put_item(Item=task)

        return {
            'statusCode': 201,
            'body': json.dumps(task)
        }

    except KeyError:
        return {
            'statusCode': 400,
            'body': json.dumps({'error': 'title is required'})
        }
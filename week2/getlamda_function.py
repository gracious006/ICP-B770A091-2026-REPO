import json
import os
import boto3
from boto3.dynamodb.conditions import Key

# created OUTSIDE the handler so it's reused on warm starts
dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table(os.environ['TABLE_NAME'])

def handler(event, context):
    try:
        # scan = get all items from the table
        result = table.scan()
        tasks = result['Items']  # already normal Python dicts — no unmarshall needed!

        return {
            'statusCode': 200,
            'headers': {'Content-Type': 'application/json'},
            'body': json.dumps(tasks)
        }

    except Exception as e:
        print(f"Error: {str(e)}")  # shows up in CloudWatch logs
        return {
            'statusCode': 500,
            'body': json.dumps({'error': 'Something went wrong'})
        }
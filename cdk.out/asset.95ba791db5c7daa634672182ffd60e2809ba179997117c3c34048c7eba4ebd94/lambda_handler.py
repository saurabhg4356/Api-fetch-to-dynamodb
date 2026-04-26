import json
import boto3
import os
import urllib.request

dynamodb = boto3.resource('dynamodb')
table_name = os.environ.get('DYNAMODB_TABLE_NAME', 'Posts')
table = dynamodb.Table(table_name)

def fetch_posts():
    url = "https://jsonplaceholder.typicode.com/posts"
    with urllib.request.urlopen(url) as response:
        data = json.loads(response.read())
    return data

def lambda_handler(event, context):
    try:
        posts = fetch_posts()

        with table.batch_writer() as batch:
            for post in posts:
                batch.put_item(
                    Item={
                        "id": str(post['id']),
                        "title": post['title'],
                        "body": post['body'],
                        "userId": str(post['userId'])
                    }
                )

        return {
            "statusCode": 200,
            "body": json.dumps({"message": "Posts inserted successfully"})
        }
    except Exception as e:
        return {
            "statusCode": 500,
            "body": json.dumps({"error": str(e)})
        }
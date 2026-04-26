from aws_cdk import (
    Stack,          
    aws_lambda as _lambda,
    aws_dynamodb as dynamodb,
)
from constructs import Construct


class AwsCdkStack(Stack):
    def __init__(self, scope: Construct, construct_id: str, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)

        # Create DynamoDB table
        table = dynamodb.Table(
            self, "PostsTable",
            partition_key=dynamodb.Attribute(name="id", type=dynamodb.AttributeType.STRING)
        )

        # Create Lambda function
        lambda_function = _lambda.Function(
            self, "FetchPostsFunction",
            runtime=_lambda.Runtime.PYTHON_3_9,
            handler="lambda_handler.lambda_handler",
            code=_lambda.Code.from_asset("lambda_function"),
            environment={
                "DYNAMODB_TABLE_NAME": table.table_name
            }
        )

        # Grant the Lambda function permissions to write to the DynamoDB table
        table.grant_write_data(lambda_function)
import aws_cdk as core
import aws_cdk.assertions as assertions

from aws_cdk_lambda_deploy.aws_cdk_lambda_deploy_stack import AwsCdkLambdaDeployStack

# example tests. To run these tests, uncomment this file along with the example
# resource in aws_cdk_lambda_deploy/aws_cdk_lambda_deploy_stack.py
def test_sqs_queue_created():
    app = core.App()
    stack = AwsCdkLambdaDeployStack(app, "aws-cdk-lambda-deploy")
    template = assertions.Template.from_stack(stack)

#     template.has_resource_properties("AWS::SQS::Queue", {
#         "VisibilityTimeout": 300
#     })

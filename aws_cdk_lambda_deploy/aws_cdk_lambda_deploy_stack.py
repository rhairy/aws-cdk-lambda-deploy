from aws_cdk import (
    Duration,
    Stack
)
from aws_cdk.aws_lambda import (
    Code,
    Function,
    Handler,
    Runtime
)
from constructs import Construct

class AwsCdkLambdaDeployStack(Stack):

    def __init__(self, scope: Construct, construct_id: str, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)

        function_from_docker_image = Function(self, "docker-image-function",
                                              code=Code.from_asset_image("myapi/src/myapi"),
                                              runtime=Runtime.FROM_IMAGE,
                                              timeout=Duration.minutes(5),
                                              handler=Handler.FROM_IMAGE)

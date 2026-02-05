import aws_cdk as core
import aws_cdk.assertions as assertions

from multistack.multistack_stack import CdkStackWithMultipleStacksStack

# example tests. To run these tests, uncomment this file along with the example
# resource in cdk_stack_with_multiple_stacks/cdk_stack_with_multiple_stacks_stack.py
def test_sqs_queue_created():
    app = core.App()
    stack = CdkStackWithMultipleStacksStack(app, "cdk-stack-with-multiple-stacks")
    template = assertions.Template.from_stack(stack)

#     template.has_resource_properties("AWS::SQS::Queue", {
#         "VisibilityTimeout": 300
#     })

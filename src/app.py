import json

from src.commons.Config import username, password, host, port, database
from src.framework.workflow_etl import WorkFlowEtl


def lambda_handler(event, context):

    # work=WorkFlowEtl(event)
    # work.run()
    print('username:',username)
    print('username:', password)
    print('username:', host)
    print('username:', port)
    print('username:', database)


    return {
        "statusCode": 200,
        "body": json.dumps({
            "message": "File processed successfully",
        }),
    }

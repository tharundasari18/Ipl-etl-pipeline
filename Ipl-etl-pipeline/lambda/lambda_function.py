import boto3

def lambda_handler(event, context):
    glue = boto3.client('glue')

    bucket = event['Records'][0]['s3']['bucket']['name']
    key = event['Records'][0]['s3']['object']['key']

    print(f"File uploaded: {key}")

    response = glue.start_job_run(
        JobName='ipl-glue-job'
    )

    print("Glue job triggered:", response)

    return {
        'statusCode': 200,
        'body': 'Success'
    }
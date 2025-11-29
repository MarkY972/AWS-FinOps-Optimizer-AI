import boto3
import os

def get_aws_ec2_instances():
    """
    Fetches a list of EC2 instances and their types from AWS.

    This function connects to the AWS API using boto3 and retrieves a list
    of all EC2 instances. For each instance, it extracts the instance ID
    and instance type.

    Note:
    - This script assumes that the AWS credentials (access key and secret key)
      and region are configured in the environment variables (AWS_ACCESS_KEY_ID,
      AWS_SECRET_ACCESS_KEY, AWS_REGION). This is a security best practice.
    - For this project, we are only fetching a list of running instances as a
      starting point. A more comprehensive solution would also inspect other
      resource types (e.g., RDS, S3, etc.).

    Returns:
        list: A list of dictionaries, where each dictionary represents an EC2
              instance and contains its ID and type.
              Example: [{'InstanceId': 'i-12345', 'InstanceType': 't2.micro'}]
    """
    # It is recommended to configure credentials via environment variables
    # for security reasons. The following lines are placeholders and should
    # not have hardcoded credentials.
    aws_access_key_id = os.environ.get("AWS_ACCESS_KEY_ID")
    aws_secret_access_key = os.environ.get("AWS_SECRET_ACCESS_KEY")
    region_name = os.environ.get("AWS_REGION", "us-east-1") # Default to us-east-1

    if not aws_access_key_id or not aws_secret_access_key:
        raise ValueError("AWS credentials are not set in environment variables.")

    ec2 = boto3.client(
        'ec2',
        aws_access_key_id=aws_access_key_id,
        aws_secret_access_key=aws_secret_access_key,
        region_name=region_name
    )

    try:
        response = ec2.describe_instances(
            Filters=[{'Name': 'instance-state-name', 'Values': ['running']}]
        )
        instances = []
        for reservation in response['Reservations']:
            for instance in reservation['Instances']:
                instances.append({
                    'InstanceId': instance['InstanceId'],
                    'InstanceType': instance['InstanceType']
                })
        return instances
    except Exception as e:
        print(f"Error fetching EC2 instances: {e}")
        return []

if __name__ == '__main__':
    # This block is for testing the function directly.
    # To run this, you would need to have your AWS credentials set as
    # environment variables.
    #
    # Example (in bash):
    # export AWS_ACCESS_KEY_ID="your_access_key"
    # export AWS_SECRET_ACCESS_KEY="your_secret_key"
    # export AWS_REGION="your_region"
    # python src/aws_data_fetcher.py
    #
    instances = get_aws_ec2_instances()
    if instances:
        print("Fetched EC2 Instances:")
        for instance in instances:
            print(f"  - ID: {instance['InstanceId']}, Type: {instance['InstanceType']}")
    else:
        print("No running EC2 instances found or an error occurred.")

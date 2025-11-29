import sys
from aws_data_fetcher import get_aws_ec2_instances
from ai_optimizer import get_ai_recommendations
from report_generator import generate_markdown_report

def main():
    """
    Main function to orchestrate the AWS cost optimization workflow.

    This script performs the following steps:
    1. Fetches AWS EC2 instance data using the `aws_data_fetcher` module.
       - Note: This step requires AWS credentials to be configured in the
         environment.
    2. Passes the instance data to the `ai_optimizer` module to get cost-saving
       recommendations.
    3. Generates a markdown report from the recommendations using the
       `report_generator` module.
    4. Prints the final markdown report to standard output, which will be
       captured by the GitHub Actions workflow.
    """
    print("Starting the AWS cost optimization bot...", file=sys.stderr)

    # Step 1: Fetch AWS EC2 instance data
    instances = get_aws_ec2_instances()

    if not instances:
        print("No running EC2 instances found.", file=sys.stderr)
        recommendations = ["No running EC2 instances found to analyze."]
    else:
        # Step 2: Get AI-powered optimization recommendations
        recommendations = get_ai_recommendations(instances)

    # Step 3: Generate the markdown report
    report = generate_markdown_report(recommendations)

    # Step 4: Print the report to standard output
    # This output will be captured by the GitHub Actions workflow.
    print(report)

    print("AWS cost optimization bot finished.", file=sys.stderr)

if __name__ == '__main__':
    main()

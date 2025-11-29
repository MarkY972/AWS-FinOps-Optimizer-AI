def get_ai_recommendations(instances):
    """
    Analyzes AWS instance data and provides optimization recommendations.

    This function simulates a call to an AI service to get recommendations
    for cost optimization. In this mock implementation, the recommendations
    are hardcoded based on simple rules. A real-world implementation would
    involve making an API call to a service like Google's Gemini or OpenAI's GPT
    and parsing the response.

    The mock logic is as follows:
    - If an instance is of type 't2.large', it recommends downsizing to 't2.medium'.
    - If an instance is of type 't2.xlarge', it recommends downsizing to 't2.large'.
    - For all other instance types, it suggests that they are already optimized.

    Args:
        instances (list): A list of dictionaries, where each dictionary
                          represents an EC2 instance and contains its ID and type.

    Returns:
        list: A list of strings, where each string is a recommendation.
    """
    recommendations = []
    for instance in instances:
        instance_id = instance['InstanceId']
        instance_type = instance['InstanceType']

        if instance_type == 't2.large':
            recommendations.append(
                f"Instance '{instance_id}' is of type 't2.large'. "
                "Recommendation: Downgrade to 't2.medium' to save costs."
            )
        elif instance_type == 't2.xlarge':
            recommendations.append(
                f"Instance '{instance_id}' is of type 't2.xlarge'. "
                "Recommendation: Downgrade to 't2.large' to save costs."
            )
        else:
            recommendations.append(
                f"Instance '{instance_id}' is of type '{instance_type}' "
                "and appears to be optimized."
            )

    return recommendations

if __name__ == '__main__':
    # This block is for testing the function directly.
    mock_instances = [
        {'InstanceId': 'i-12345', 'InstanceType': 't2.large'},
        {'InstanceId': 'i-67890', 'InstanceType': 't2.xlarge'},
        {'InstanceId': 'i-abcde', 'InstanceType': 't2.micro'},
    ]

    recommendations = get_ai_recommendations(mock_instances)

    print("AI Optimization Recommendations:")
    for rec in recommendations:
        print(f"- {rec}")

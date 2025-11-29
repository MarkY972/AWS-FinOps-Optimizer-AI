# Smart Cost Optimization Bot for AWS Infrastructure

## Project Overview

This project is a **Smart Cost Optimization Bot for AWS Infrastructure** that automates the process of evaluating infrastructure usage and costs. When triggered, it uses an AI agent to suggest right-sizing or removal of unused resources, helping to optimize costs and improve financial operations (FinOps).

The bot is designed to be run as a GitHub Actions workflow, which generates a markdown report and posts it as a new GitHub issue. This provides a clear and actionable summary of the recommendations.

## Key Features

- **AWS Data Fetching**: Pulls AWS usage and cost data using `boto3`.
- **AI-Powered Recommendations**: An AI agent parses usage reports and recommends actions, such as downgrading instance types or removing unused resources.
- **Automated Reporting**: The scheduled job outputs a markdown report as a GitHub issue, making it easy to track and act on the recommendations.
- **GitHub Actions Integration**: The entire process is automated and can be triggered manually from the GitHub UI.

## Technology Stack

- **Python**: The core language for the scripting.
- **boto3**: The AWS SDK for Python, used to interact with AWS services.
- **Google Gemini / OpenAI GPT (or any other AI service)**: The AI agent for generating recommendations. (This project uses a mock implementation that can be easily replaced).
- **GitHub Actions**: For automating the workflow.

## How to Run the Project

To run this project, you will need to have an AWS account and a GitHub repository.

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/AWS-FinOps-Optimizer-AI.git
cd AWS-FinOps-Optimizer-AI
```

### 2. Set Up AWS Credentials

The script requires AWS credentials to access your account. It is recommended to use environment variables for this.

For the GitHub Actions workflow, you need to add the following secrets to your repository's settings (`Settings > Secrets and variables > Actions`):

- `AWS_ACCESS_KEY_ID`: Your AWS access key.
- `AWS_SECRET_ACCESS_KEY`: Your AWS secret key.

You can also set the `AWS_REGION` in the `.github/workflows/main.yml` file.

### 3. Run the GitHub Actions Workflow

The workflow is manually triggered. To run it:

1. Go to the "Actions" tab in your GitHub repository.
2. Select the "AWS Cost Optimization Bot" workflow from the list.
3. Click the "Run workflow" button.

Once the workflow completes, a new issue will be created in your repository with the cost optimization report.

### 4. Running Locally (Optional)

You can also run the script locally for development and testing.

First, install the dependencies:

```bash
pip install -r requirements.txt
```

Then, set your AWS credentials as environment variables:

```bash
export AWS_ACCESS_KEY_ID="your_access_key"
export AWS_SECRET_ACCESS_KEY="your_secret_key"
export AWS_REGION="your_region"
```

Finally, run the main script:

```bash
python src/main.py
```

## How the AI Integration Works

The AI integration is designed to be modular and replaceable. In this project, we use a mock AI agent (`src/ai_optimizer.py`) that returns hardcoded recommendations based on simple rules.

To replace the mock implementation with a real AI service (e.g., Google's Gemini API), you would need to:

1. **Modify `src/ai_optimizer.py`**:
   - Import the necessary library for your chosen AI service.
   - In the `get_ai_recommendations` function, make an API call to the service.
   - Pass the AWS instance data to the AI model and ask it to generate recommendations.
   - Parse the response from the AI and format it into a list of strings.

2. **Add API Keys to GitHub Secrets**:
   - If your AI service requires an API key, add it to your repository's secrets.
   - Update the GitHub Actions workflow to pass the secret to the script as an environment variable.

### Example with a hypothetical AI service:

```python
# In src/ai_optimizer.py
import os
import ai_service_library

def get_ai_recommendations(instances):
    api_key = os.environ.get("AI_API_KEY")
    ai_service_library.configure(api_key)

    prompt = f"Analyze the following AWS EC2 instances and provide cost optimization recommendations: {instances}"
    response = ai_service_library.generate(prompt)

    return response.recommendations
```

This modular approach allows you to easily integrate any AI service that fits your needs.

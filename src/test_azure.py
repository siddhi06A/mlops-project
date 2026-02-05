from azure.ai.ml import MLClient
from azure.identity import DefaultAzureCredential


try:
    ml_client = MLClient.from_config(credential=DefaultAzureCredential())
    print("--- Success! ---")
    print(f"Connected to Workspace: {ml_client.workspace_name}")
except Exception as e:
    print("Connection failed. Check if config.json is in the main folder.")
    print(e)
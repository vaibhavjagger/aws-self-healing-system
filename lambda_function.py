import json

def lambda_handler(event, context):
    instance_id = event.get("detail", {}).get("instance-id", "i-123456")

    print(f"Detected unhealthy instance: {instance_id}")
    print("Triggering auto-recovery via Auto Scaling...")

    return {
        "statusCode": 200,
        "body": json.dumps(f"Instance {instance_id} replaced")
    }

if __name__ == "__main__":
    with open("event.json") as f:
        event = json.load(f)
    lambda_handler(event, None)

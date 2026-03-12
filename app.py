import json
import os
import http.client
from dotenv import load_dotenv
load_dotenv() if os.path.exists('.env') else None

def lambda_handler(event, context):
    # Configuration from Environment Variables
    # Example: https://your-api-domain.com/dtop/api/v3/policyPersonalizer
    api_host = os.environ['API_HOST'] 
    api_path = "/dtop/api/v3/policyPersonalizer/policy-personalizer/golden-elements/regenerate"
    auth_token = os.environ['AUTH_TOKEN']
    
    template_id = "DTOM-L2A-ENT-DTOM-CPS-004"
    update_type = "template"
    
    payload = json.dumps({
        "template_id": template_id,
        "update_type": update_type
    })
    
    headers = {
        'Authorization': f'Bearer {auth_token}',
        'Content-Type': 'application/json'
    }
    
    try:
        # Using http.client to avoid adding 'requests' library dependencies in Lambda
        conn = http.client.HTTPSConnection(api_host)
        conn.request("POST", api_path, payload, headers)
        
        response = conn.getresponse()
        data = response.read().decode()
        
        print(f"Status: {response.status}")
        print(f"Response: {data}")
        
        return {
            'statusCode': response.status,
            'body': json.dumps({'message': f'Regeneration triggered for {template_id}', 'backend_response': data})
        }
    except Exception as e:
        print(f"Error: {str(e)}")
        return {
            'statusCode': 500,
            'body': json.dumps({'error': str(e)})
        }
    
lambda_handler({},{})
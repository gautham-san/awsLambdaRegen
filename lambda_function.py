import json
import os
import http.client

def lambda_handler(event, context):
    # Configuration from AWS Environment Variables
    api_host = os.environ.get('API_HOST') 
    auth_token = os.environ.get('AUTH_TOKEN')
    
    # Path starting with /
    api_path = "/dtop/api/v3/policyPersonalizer/policy-personalizer/golden-elements/regenerate"
    
    template_id = "DTOM-L2A-ENT-DTOM-CPS-004"
    update_type = "template"
    
    payload = json.dumps({
        "template_id": template_id,
        "update_type": update_type
    })
    
    headers = {
        'Authorization': f'Bearer {auth_token}',
        'Content-Type': 'application/json',
        'ngrok-skip-browser-warning': 'true' # Required for ngrok free tier
    }
    
    try:
        # Connect via HTTPS (ngrok default)
        conn = http.client.HTTPSConnection(api_host)
        conn.request("POST", api_path, payload, headers)
        
        response = conn.getresponse()
        data = response.read().decode()
        
        print(f"Status: {response.status}")
        print(f"Response: {data}")
        
        return {
            'statusCode': response.status,
            'body': json.dumps({
                'message': f'Regeneration triggered for {template_id}', 
                'backend_status': response.status,
                'backend_response': data
            })
        }
    except Exception as e:
        print(f"Error: {str(e)}")
        return {
            'statusCode': 500,
            'body': json.dumps({'error': str(e)})
        }
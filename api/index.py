from flask import Flask, request, Response
import requests

app = Flask(__name__)

TARGET_BASE_URL = "https://auth.ssccglpinnacle.com"

@app.route('/api/<path:endpoint>', methods=['GET'])
def proxy(endpoint):
    url = f"{TARGET_BASE_URL}/api/{endpoint}"
    
    headers = {
        'accept': '*/*',
        'accept-language': 'en-US,en;q=0.9',
        'origin': 'https://videos.ssccglpinnacle.com',
        'referer': 'https://videos.ssccglpinnacle.com/',
        'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/145.0.0.0 Safari/537.36',
        'sec-ch-ua-platform': '"Windows"',
        'sec-fetch-dest': 'empty',
        'sec-fetch-mode': 'cors',
        'sec-fetch-site': 'same-site',
    }

    try:
        # Stream=True zaroori hai bade PDFs ke liye
        response = requests.get(url, headers=headers, stream=True)
        
        excluded_headers = ['content-encoding', 'content-length', 'transfer-encoding', 'connection']
        resp_headers = [
            (name, value) for (name, value) in response.raw.headers.items()
            if name.lower() not in excluded_headers
        ]

        return Response(response.content, response.status_code, resp_headers)
    except Exception as e:
        return f"Proxy Error: {str(e)}", 500

# Vercel ko sirf 'app' chahiye, app.run() ki zarurat nahi hai

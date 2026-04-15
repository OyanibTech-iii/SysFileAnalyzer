import hashlib
import requests

class Scanner:
    @staticmethod
    def get_file_hash(path):
        sha256_hash = hashlib.sha256()
        with open(path, "rb") as f:
            for byte_block in iter(lambda: f.read(4096), b""):
                sha256_hash.update(byte_block)
        return sha256_hash.hexdigest()

    @staticmethod
    def check_virustotal(file_hash, api_key):
        if not api_key:
            return "Missing API Key"
        
        url = f"https://www.virustotal.com/api/v3/files/{file_hash}"
        headers = {"x-apikey": api_key}
        
        try:
            response = requests.get(url, headers=headers, timeout=10)
            if response.status_code == 200:
                data = response.json()
                stats = data['data']['attributes']['last_analysis_stats']
                malicious = stats.get('malicious', 0)
                return "Malicious" if malicious > 0 else "Clean"
            elif response.status_code == 404:
                return "Unknown (Not in database)"
            else:
                return f"Error: {response.status_code}"
        except Exception as e:
            return f"Connection Error: {str(e)}"
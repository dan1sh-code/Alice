"""External integrations for Alice"""

from typing import Dict, Any
import requests

class ExternalIntegration:
    """Handle external service integrations"""
    
    def __init__(self):
        """Initialize external integrations"""
        self.integrations: Dict[str, Dict[str, Any]] = {}
    
    def register_integration(self, name: str, config: Dict[str, Any]):
        """Register an external service integration"""
        self.integrations[name] = config
    
    def call_api(self, integration_name: str, endpoint: str, 
                 method: str = "GET", **kwargs) -> Dict[str, Any]:
        """Call an external API"""
        if integration_name not in self.integrations:
            return {"error": f"Integration '{integration_name}' not found"}
        
        config = self.integrations[integration_name]
        base_url = config.get("base_url", "")
        headers = config.get("headers", {})
        
        url = f"{base_url}{endpoint}"
        
        try:
            if method == "GET":
                response = requests.get(url, headers=headers, params=kwargs)
            elif method == "POST":
                response = requests.post(url, headers=headers, json=kwargs)
            else:
                return {"error": f"Unsupported method: {method}"}
            
            return response.json()
        except Exception as e:
            return {"error": str(e)}
    
    def list_integrations(self) -> list:
        """List all registered integrations"""
        return list(self.integrations.keys())
    
    def get_integration_config(self, name: str) -> Dict[str, Any]:
        """Get integration configuration"""
        return self.integrations.get(name, {})
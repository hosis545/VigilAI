"""
Locust load test — VigilAI ML + Triage endpoints.
Run: locust -f tests/load/locust_vigilai.py --host http://localhost:8500
"""

from locust import HttpUser, between, task


class VigilAIUser(HttpUser):
    wait_time = between(0.5, 2.0)

    @task(5)
    def health(self):
        self.client.get("/health")

    @task(3)
    def predict(self):
        self.client.post(
            "/predict",
            json={"features": [0.0] * 77, "model_name": "random_forest"},
        )

    @task(1)
    def explain(self):
        self.client.post(
            "/explain",
            json={"features": [0.0] * 77, "model_name": "random_forest", "method": "shap", "top_k": 5},
        )

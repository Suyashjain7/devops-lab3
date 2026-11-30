from locust import HttpUser, task, between


class FeatureFlagUser(HttpUser):
    wait_time = between(1, 2)

    @task(3)
    def visit_homepage(self):
        self.client.get("/", name="Homepage")

    @task(2)
    def check_health(self):
        self.client.get("/health", name="Health Check")

    @task(2)
    def check_feature_flags(self):
        self.client.get("/api/flags", name="Feature Flags API")

    @task(1)
    def fetch_application_data(self):
        self.client.get("/api/data", name="Application Data API")

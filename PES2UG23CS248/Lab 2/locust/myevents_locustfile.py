from locust import HttpUser, task, between

class MyEventsUser(HttpUser):
    host = "http://localhost:8000"
    wait_time = between(0.5, 1)  # Reduced wait time for higher throughput
    
    def on_start(self):
        """Initialize user data once per user"""
        self.username = "locust_user"

    @task
    def view_my_events(self):
        """View user's registered events"""
        with self.client.get(
            "/my-events",
            params={"user": self.username},
            catch_response=True,
            name="/my-events"
        ) as response:
            if response.status_code != 200:
                response.failure(f"Failed with status {response.status_code}")

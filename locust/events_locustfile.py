from locust import HttpUser, task, between

class EventsUser(HttpUser):
    wait_time = between(0.5, 1)   # Reduced wait time to increase throughput

    @task
    def view_events(self):
        # Simulate realistic paginated access
        self.client.get(
            "/events?page=1&limit=10",
            name="/events (paginated)"
        )
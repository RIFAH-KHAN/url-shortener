from locust import HttpUser , task, between

CODE = "QhS3vk"   

class RedirectUser(HttpUser):
    wait_time = between(0.01, 0.1)

    @task
    def redirec(self):
        self.client.get(f"/{CODE}", allow_redirects=False)
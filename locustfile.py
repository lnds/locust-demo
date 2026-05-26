from locust import HttpUser, task, between


class BookStoreUser(HttpUser):
    """Simula un usuario navegando la BookStore."""

    wait_time = between(1, 3)

    @task(3)
    def browse_books(self):
        self.client.get("/books")

    @task(2)
    def search_book(self):
        self.client.get("/books/search?q=security")

    @task(2)
    def view_book(self):
        self.client.get("/books/1")

    @task(1)
    def login_attempt(self):
        self.client.post("/login", json={
            "username": "user@test.com",
            "password": "test123",
        })


class AggressiveUser(HttpUser):
    """Simula un atacante intentando fuerza bruta."""

    wait_time = between(0.1, 0.5)
    weight = 1

    @task
    def brute_force_login(self):
        self.client.post("/login", json={
            "username": "admin@bookstore.com",
            "password": "password123",
        })

    @task
    def scan_endpoints(self):
        self.client.get("/books/9999")

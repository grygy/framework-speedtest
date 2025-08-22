import random

from locust import HttpUser, LoadTestShape, between, task


class BaseAddNameAPIUser(HttpUser):
    """Base class with shared functionality for all framework tests"""
    wait_time = between(0.1, 0.5)  # Wait 0.1-0.5 seconds between requests for high RPS
    
    # Test data variations
    names = [
        "John Doe", "Jane Smith", "Bob Johnson", "Alice Brown", 
        "Charlie Davis", "Emma Wilson", "David Miller", "Sarah Garcia"
    ]
    
    cities = [
        "New York", "Los Angeles", "Chicago", "Houston", 
        "Phoenix", "Philadelphia", "San Antonio", "San Diego"
    ]
    
    countries = ["USA", "Canada", "UK", "Germany", "France"]
    
    occupations = [
        "Software Engineer", "Data Scientist", "Product Manager", 
        "Designer", "Teacher", "Doctor", "Lawyer", "Consultant"
    ]

    def generate_test_payload(self):
        """Generate random test data for the API"""
        name = random.choice(self.names)
        city = random.choice(self.cities)
        country = random.choice(self.countries)
        occupation = random.choice(self.occupations)
        age = random.randint(18, 80)
        
        # Generate random birthdate based on age
        import datetime
        current_year = datetime.datetime.now().year
        birth_year = current_year - age
        birth_month = random.randint(1, 12)
        birth_day = random.randint(1, 28)  # Using 28 to avoid invalid dates
        
        return {
            "name": name,
            "birthdate": f"{birth_year}-{birth_month:02d}-{birth_day:02d}",
            "email": f"{name.lower().replace(' ', '.')}@example.com",
            "age": age,
            "city": city,
            "country": country,
            "occupation": occupation,
            "phone": f"+1-555-{random.randint(100, 999)}-{random.randint(1000, 9999)}",
            "isActive": random.choice([True, False])
        }

    @task
    def add_name(self):
        """Test the POST /api/names endpoint"""
        payload = self.generate_test_payload()
        
        with self.client.post("/api/names", json=payload, catch_response=True) as response:
            if response.status_code == 200 or response.status_code == 201:
                response.success()
            else:
                response.failure(f"Got status {response.status_code}: {response.text}")


class RampUpLoadShape(LoadTestShape):
    """
    Custom load shape that:
    - Ramps from 1 to 1400 RPS over 3 minutes (180s) - slower ramp
    - Holds at 1400 RPS for 1 minute (60s)
    - Total test duration: 4 minutes (240s)
    """
    
    def tick(self):
        run_time = self.get_run_time()
        
        # Phase 1: Ramp up from 1 to 1400 users over 180 seconds (3 minutes)
        if run_time < 180:
            # Linear ramp: start with ~3 users (to get ~1 RPS), end with ~420 users (to get ~1400 RPS)
            # With wait_time of 0.1-0.5s average 0.3s, each user does ~3.33 requests per second
            # So to get 1400 RPS we need ~420 users
            user_count = int(3 + (2000 * run_time / 180))  # 3 to 420 users over 3 minutes
            spawn_rate = max(1, user_count // 15)  # Slower spawn rate for gradual ramp
            return (user_count, spawn_rate)
        
        # Phase 2: Hold at maximum load for 60 seconds (180s to 240s)
        elif run_time < 240:
            return (420, 5)  # Hold at ~420 users to maintain ~1400 RPS
        
        # Stop the test after 240 seconds (4 minutes)
        else:
            return None


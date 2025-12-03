import unittest
import hello_world

class HelloWorldTestCase(unittest.TestCase):
    def setUp(self):
        # Set up a test client for the Flask app
        self.app = hello_world.app.test_client()
        self.app.testing = True

    def test_greet(self):
        # Test the greet function directly
        expected_greeting = 'Welcome to CI/CD 101 using GitHub Actions!'
        self.assertEqual(hello_world.greet(), expected_greeting)

    def test_hello_world_route(self):
        # Test the actual route/endpoint
        response = self.app.get('/greeting')
        # Check if the page loads successfully (200 OK)
        self.assertEqual(response.status_code, 200)
        # Check if our greeting is somewhere in the HTML response
        self.assertIn(b'Welcome to CI/CD 101 using GitHub Actions!', response.data)

if __name__ == '__main__':
    unittest.main()
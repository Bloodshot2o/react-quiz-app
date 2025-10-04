import unittest
from app import app

class TestScoring(unittest.TestCase):
    def test_correct_score(self):
        client = app.test_client()
        response = client.post('/api/submit', json={
            "answers": [
                {"question_id": 1, "selected_option_id": 1}
            ]
        })
        data = response.get_json()
        self.assertIn("score", data)
        self.assertIsInstance(data["score"], int)

if __name__ == '__main__':
    unittest.main()

import unittest
from chatbot.bot import MentalHealthChatbot


class TestMentalHealthChatbot(unittest.TestCase):
    def setUp(self):
        self.bot = MentalHealthChatbot()

    def test_crisis_detection(self):
        msg = "I want to end my life"
        self.assertTrue(self.bot.detect_crisis(msg))

    def test_non_crisis_detection(self):
        msg = "I'm feeling a bit anxious"
        self.assertFalse(self.bot.detect_crisis(msg))

    def test_crisis_response(self):
        msg = "I want to die"
        response = self.bot.chat(msg)
        self.assertIn("988", response)

    def test_add_message(self):
        self.bot.add_message("user", "Hello")
        self.assertEqual(len(self.bot.conversation_history), 1)


if __name__ == "__main__":
    unittest.main()

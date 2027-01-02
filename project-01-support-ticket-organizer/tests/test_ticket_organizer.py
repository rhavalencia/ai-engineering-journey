import unittest
import csv
import tempfile
import os

from unittest.mock import patch
from main import classify_ticket, save_ticket_to_csv, get_customer_age


class TestTicketClassification(unittest.TestCase):

    def test_account_access(self):
        result = classify_ticket(
            "I cannot login to my account"
        )

        self.assertEqual(result, "Account Access")


    def test_payment_issue(self):
        result = classify_ticket("My payment failed")
        self.assertEqual(result, "Payment Issue")
        

    def test_order_inquiry(self):
        result = classify_ticket("My delivery is delayed")
        self.assertEqual(result, "Order Inquiry")
        
        
    def test_general_inquiry(self):
        result = classify_ticket("I have a question")
        self.assertEqual(result, "General Inquiry")
    
    
    def test_uppercase_message(self):
        result = classify_ticket("LOGIN problem")
        self.assertEqual(result, "Account Access")
    
    
    def test_message_with_spaces(self):
        result = classify_ticket("   payment failed   ")
        self.assertEqual(result, "Payment Issue")
    
    
    def test_unknown_message(self):
        result = classify_ticket("I need help")
        self.assertEqual(result, "General Inquiry")
    
    
class TestTicketPersistence(unittest.TestCase):

    def setUp(self):
        self.temp_file = tempfile.NamedTemporaryFile(
            mode="w",
            delete=False,
            suffix=".csv"
        )

        self.file_path = self.temp_file.name
        self.temp_file.close()
        
        
    def test_save_ticket_creates_csv_record(self):
        save_ticket_to_csv(
            "Test Customer",
            "test@email.com",
            25,
            True,
            "Cannot login",
            "Account Access",
            file_path=self.file_path
        )

        with open(self.file_path, "r", newline="", encoding="utf-8") as file:
            reader = csv.reader(file)
            rows = list(reader)

            self.assertEqual(len(rows), 2)
            self.assertEqual(rows[0][0], "customer_name")
            self.assertEqual(rows[1][0], "Test Customer")
            self.assertEqual(rows[1][3], "Active")
    
    
    def test_saving_multiple_tickets_does_not_duplicate_header(self):
        save_ticket_to_csv(
            "Customer One",
            "one@email.com",
            25,
            True,
            "Cannot login",
            "Account Access",
            file_path=self.file_path
        )

        save_ticket_to_csv(
            "Customer Two",
            "two@email.com",
            30,
            False,
            "Payment failed",
            "Payment Issue",
            file_path=self.file_path
        )

        with open(
            self.file_path,
            "r",
            newline="",
            encoding="utf-8"
        ) as file:
            rows = list(csv.reader(file))

        self.assertEqual(len(rows), 3)
        self.assertEqual(rows[1][0], "Customer One")
        self.assertEqual(rows[2][0], "Customer Two")
        self.assertEqual(
            sum(1 for row in rows if row[0] == "customer_name"),
            1
        )
    
    def tearDown(self):
        os.remove(self.file_path)


class TestCustomerAge(unittest.TestCase):

    @patch("builtins.input", side_effect=["17", "21"])
    def test_rejects_underage_then_accepts_valid_age(self, mock_input):
        age = get_customer_age()

        self.assertEqual(age, 21)
        self.assertEqual(mock_input.call_count, 2)


    @patch("builtins.input", side_effect=["abc", "21.5", "-5", "0", "21"])
    def test_handles_invalid_inputs(self, mock_input):
        age = get_customer_age()

        self.assertEqual(age, 21)
        self.assertEqual(mock_input.call_count, 5)

    @patch("builtins.input", return_value="18")
    def test_accepts_minimum_age(self, mock_input):
        age = get_customer_age()

        self.assertEqual(age, 18)
        mock_input.assert_called_once()


if __name__ == "__main__":
    unittest.main()
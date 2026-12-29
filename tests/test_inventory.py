import unittest
from services.data_service import generate_id, find_by_id

class InventoryUtilityTests(unittest.TestCase):
    def test_generate_id_empty(self):
        self.assertEqual(generate_id([], "id"), 1)
    def test_generate_id_next(self):
        self.assertEqual(generate_id([{"id": 1}, {"id": 4}], "id"), 5)
    def test_find_by_id(self):
        rows = [{"product_id": 3, "name": "Pen"}]
        self.assertEqual(find_by_id(rows, "product_id", "3")["name"], "Pen")
    def test_find_missing(self):
        self.assertIsNone(find_by_id([], "id", 9))

if __name__ == "__main__":
    unittest.main()

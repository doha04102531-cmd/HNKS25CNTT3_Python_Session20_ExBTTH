import unittest

from btth import calculate_total_revenue


class TestRevenue(unittest.TestCase):

    def test_booked_and_cancelled_tickets(self):
        """
        Test doanh thu chỉ tính vé Booked.
        """
        tickets = [
            {
                "ticket_id": "T01",
                "price": 500.0,
                "status": "Booked"
            },
            {
                "ticket_id": "T02",
                "price": 300.0,
                "status": "Cancelled"
            },
            {
                "ticket_id": "T03",
                "price": 200.0,
                "status": "Booked"
            }
        ]

        self.assertEqual(
            calculate_total_revenue(tickets),
            700.0
        )

    def test_empty_ticket_list(self):
        """
        Test danh sách rỗng.
        """
        self.assertEqual(
            calculate_total_revenue([]),
            0.0
        )


if __name__ == "__main__":
    unittest.main()

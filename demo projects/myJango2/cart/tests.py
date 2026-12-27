from django.test import TestCase


class CartItemsViewTests(TestCase):
    def test_cart_items_page_renders_items(self):
        response = self.client.get('/cart/cart-items/')

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Product 1 - Quantity: 2 - Price: $10.99')
        self.assertContains(response, 'Product 2 - Quantity: 1 - Price: $20.99')
        self.assertContains(response, 'Product 3 - Quantity: 3 - Price: $15.99')

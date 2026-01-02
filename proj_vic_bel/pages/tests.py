from django.test import SimpleTestCase

class SimpleTests(SimpleTestCase):
    def test_home_page_status_code(self):
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)

    def test_about_page_status_code(self):
        response = self.client.get('/about/')
        self.assertEqual(response.status_code, 200)

    def test_view_uses_correct_template(self):
        response = self.client.get('/')
        self.assertTemplateUsed(response, 'home.html')

    def test_about_view_uses_correct_template(self):
        response = self.client.get('/about/')
        self.assertTemplateUsed(response, 'about.html')

    def test_text_page_status_code(self):
        response = self.client.get('/text/')
        self.assertEqual(response.status_code, 200)

    def test_resume_page_status_code(self):
        response = self.client.get('/resume/')
        self.assertEqual(response.status_code, 200)
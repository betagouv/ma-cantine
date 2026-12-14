from django.test import TestCase

from data.factories import BlogPostFactory


class BlogPostModelSaveTest(TestCase):
    def test_body_is_sanitized(self):
        # on create
        blog_post = BlogPostFactory(body='<p>Bonjour <img src="x" onerror="alert(1)"><script>alert(2)</script></p>')
        blog_post.refresh_from_db()
        self.assertEqual(blog_post.body, '<p>Bonjour <img src="x"></p>')
        # on update
        blog_post.body = '<a href="javascript:alert(1)">lien</a>'
        blog_post.save()
        blog_post.refresh_from_db()
        self.assertEqual(blog_post.body, '<a rel="noopener noreferrer">lien</a>')

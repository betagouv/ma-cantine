from django.test import TestCase

from data.factories import VideoTutorialFactory


class VideoTutorialModelSaveTest(TestCase):
    def test_transcription_is_sanitized(self):
        # on create
        video_tutorial = VideoTutorialFactory(
            transcription='<p>Bonjour <img src="x" onerror="alert(1)"><script>alert(2)</script></p>'
        )
        video_tutorial.refresh_from_db()
        self.assertEqual(video_tutorial.transcription, '<p>Bonjour <img src="x"></p>')
        # on update
        video_tutorial.transcription = '<a href="javascript:alert(1)">lien</a>'
        video_tutorial.save()
        video_tutorial.refresh_from_db()
        self.assertEqual(video_tutorial.transcription, '<a rel="noopener noreferrer">lien</a>')

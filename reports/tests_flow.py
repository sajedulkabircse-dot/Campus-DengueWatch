import io, tempfile
from PIL import Image
from django.core.files.uploadedfile import SimpleUploadedFile as F
from django.test import TestCase, override_settings
from accounts.models import RegisteredUser as U
from reports.models import Report

@override_settings(MEDIA_ROOT=tempfile.mkdtemp())
class Flow(TestCase):
    def test_flow(self):
        a,t,u=[U.objects.create_user(f'{r}@x.com','p',full_name=r,role=r) for r in ('ADMIN','AUTHORITY','REGISTERED')]
        r=Report.objects.create(latitude=23,longitude=90,category='STAGNANT_WATER',user=u)
        self.client.force_login(u)
        self.assertEqual(self.client.post(f'/dashboard/{r.id}/delete/').status_code,403)
        self.client.force_login(a); self.client.get('/dashboard/')
        self.client.post(f'/dashboard/{r.id}/assign/',{'team':t.id})
        self.client.force_login(t); self.assertContains(self.client.get('/dashboard/'),'Mark as sprayed')
        b=io.BytesIO(); Image.new('RGB',(5,5)).save(b,'PNG')
        self.client.post(f'/dashboard/{r.id}/spray/',{'note':'ok','after_photo':F('a.png',b.getvalue())})
        r.refresh_from_db(); self.assertEqual(r.status,'SPRAYED')
        self.client.force_login(a); self.client.post(f'/dashboard/{r.id}/delete/')
        self.assertFalse(Report.objects.exists())

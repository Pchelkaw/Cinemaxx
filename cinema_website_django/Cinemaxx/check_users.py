#!/usr/bin/env python
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'Cinemaxx.settings')
django.setup()

from django.contrib.auth import get_user_model

User = get_user_model()
users = User.objects.all()

print('Total users:', users.count())
for user in users:
    print(f'User: {user.email}')

if users.count() == 0:
    user = User.objects.create_user(email='test@example.com', password='testpass123')
    print('Created test user:', user.email)

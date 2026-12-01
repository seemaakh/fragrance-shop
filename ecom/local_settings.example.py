# Copy this file to local_settings.py and fill in your own values.
SECRET_KEY = 'put-any-long-random-string-here'
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'project_database',
        'USER': 'postgres',
        'PASSWORD': 'your-postgres-password',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}

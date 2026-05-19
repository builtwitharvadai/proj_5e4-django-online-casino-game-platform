"""Settings package initialization.

Imports the appropriate settings module based on the ENVIRONMENT environment
variable. Falls back to the development settings when ENVIRONMENT is unset
or set to an unrecognized value.
"""
import os

ENVIRONMENT = os.environ.get('ENVIRONMENT', 'development').lower()

if ENVIRONMENT == 'production':
    from .production import *  # noqa: F401,F403
else:
    from .development import *  # noqa: F401,F403

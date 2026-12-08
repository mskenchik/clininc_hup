# clininc_hup

Set `DJANGO_SECRET_KEY` before starting Django. In PowerShell, generate a development key with:

```powershell
$env:DJANGO_SECRET_KEY = python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

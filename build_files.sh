#!/bin/bash
if command -v uv &> /dev/null; then
    uv pip install --system -r requirements.txt
else
    python3 -m pip install --break-system-packages -r requirements.txt || pip install --break-system-packages -r requirements.txt
fi

python3 manage.py collectstatic --noinput --clear || python manage.py collectstatic --noinput --clear

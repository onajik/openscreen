# Recipe Agent

Ten skrypt to prosty agent AI, który codziennie generuje przepis na ciasto lub deser za pomocą API OpenAI i wysyła go na podany adres email (kijano@poczta.fm).

## Wymagania
- Python 3.7+
- Pakiet `openai` (zainstaluj za pomocą `pip install openai`)

## Konfiguracja
Aby skrypt działał poprawnie, musisz ustawić następujące zmienne środowiskowe przed jego uruchomieniem:

- `OPENAI_API_KEY`: Twój klucz API do OpenAI.
- `EMAIL_SENDER`: Adres email, z którego mają być wysyłane wiadomości (np. Twoje konto Gmail).
- `EMAIL_PASSWORD`: Hasło do Twojego konta email. **Uwaga dla użytkowników Gmaila:** Ze względów bezpieczeństwa, Google wymaga użycia "Haseł aplikacji" (App Passwords) zamiast Twojego zwykłego hasła do konta, jeśli używasz SMTP.
- Opcjonalnie: `SMTP_SERVER` (domyślnie `smtp.gmail.com`) i `SMTP_PORT` (domyślnie `587`).

Przykład konfiguracji zmiennych w systemie Linux/macOS:
```bash
export OPENAI_API_KEY="twoj-klucz-openai"
export EMAIL_SENDER="twoj-email@gmail.com"
export EMAIL_PASSWORD="twoje-haslo-aplikacji"
```

## Uruchamianie Automatyczne (Cron)
Aby skrypt uruchamiał się codziennie o określonej porze (np. o 8:00 rano), możesz dodać zadanie do crona w systemach typu Unix.

1. Otwórz edytor crontab:
```bash
crontab -e
```

2. Dodaj poniższą linię na końcu pliku (pamiętaj, aby podać pełne ścieżki):
```bash
0 8 * * * export OPENAI_API_KEY="twój-klucz"; export EMAIL_SENDER="twój-email@gmail.com"; export EMAIL_PASSWORD="twoje-haslo"; /sciezka/do/pythona /sciezka/do/recipe_agent.py >> /sciezka/do/logów/recipe.log 2>&1
```

Alternatywnie, możesz stworzyć mały skrypt bash (np. `run_recipe_agent.sh`), który ładuje zmienne środowiskowe i uruchamia skrypt Pythonowy, a następnie dodać ten skrypt bash do crona.

### Przykład `run_recipe_agent.sh`:
```bash
#!/bin/bash
export OPENAI_API_KEY="twój-klucz"
export EMAIL_SENDER="twój-email@gmail.com"
export EMAIL_PASSWORD="twoje-haslo"

python /sciezka/do/recipe_agent.py
```

I w crontabie:
```bash
0 8 * * * /sciezka/do/run_recipe_agent.sh >> /sciezka/do/recipe.log 2>&1
```

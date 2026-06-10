# API Automation Framework

Python · Requests · PyTest · pytest-html

## Stack
- **Language:** Python 3.11+
- **HTTP Client:** Requests
- **Test Runner:** PyTest
- **Reporting:** pytest-html
- **Pattern:** Controller/Request Layer

## Setup

```bash
git clone https://github.com/your-username/api-automation-framework.git
cd api-automation-framework
pip install -r requirements.txt
```

## Run Tests

```bash
pytest
```

HTML report is generated at `reports/report.html`.

## Environment Variables (optional)

Create a `.env` file:

```
BASE_URL=https://reqres.in/api
AUTH_TOKEN=your_token_here
```

## CI/CD

GitHub Actions runs tests on every push and uploads the HTML report as an artifact.
# Inbox Router
Turn exported support emails into a CSV triage report. A team can check the suggested queue before assigning a ticket. No mailbox permissions, outgoing messages or attachment execution.

## Try it on macOS or Linux
With Python 3.10+ in this directory, run

```sh
python3 router.py samples
cat report.csv
python3 -m unittest -v
```

| Example subject | Rule-based result |
|---|---|
| Invoice requested | Billing |
| App crash | Support |
| Demo | Sales |
| Payment error | Review |

The last email matches two queues. A human decides where it goes. See example.csv for the full output. Each run replaces report.csv. SHA-256 identifies byte-identical duplicates within each run. The report omits sender addresses, subjects and message bodies.

## Optional local AI mode
With Ollama running locally and a local model installed, substitute its name below.

```sh
python3 router.py samples --model qwen3:4b
```

This sends up to 4,000 characters of subject and plain text to the local Ollama endpoint. Use synthetic messages and a locally hosted model. Invalid labels and timeouts go to Review. The model can misclassify messages. No automatic action is taken.

## Scope
Prototype for small folders of trusted .eml exports. HTML-only messages use the subject. Attachments are counted only. No live mailbox sync, OCR or persistent deduplication. The tests simulate the model API. Only publish the synthetic samples in this repository.

## Docker demo
Run these commands from the project root. The container processes the four sample emails without network access.

```sh
docker build -t inbox-router .
docker create --network none --name inbox-demo inbox-router
docker start -a inbox-demo
docker cp inbox-demo:/output/report.csv ./docker-report.csv
docker rm inbox-demo
```

GitHub Actions runs the unit tests and compares the sample report with example.csv on Python 3.10, 3.12 and 3.13.

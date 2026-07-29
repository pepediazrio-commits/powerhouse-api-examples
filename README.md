# PowerHouse Enterprise API examples

Official, minimal examples for connecting a licensed server-side application to the PowerHouse Enterprise sports picks API.

This repository contains integration examples only. It does not contain PowerHouse production source code, customer data, live picks, or credentials.

## Before you start

You need:

- a licensed PowerHouse Enterprise API key;
- a server, protected function, or local development environment;
- an approved licence for the sports, fields, territories, and publishing channels you intend to use.

Never place a PowerHouse API key in browser JavaScript, a mobile bundle, screenshots, analytics, logs, support tickets, or source control.

## 1. Configure the environment

Copy `.env.example` to a local `.env` file and provide the key issued during technical onboarding:

```dotenv
POWERHOUSE_API_KEY=ph_live_YOUR_KEY
POWERHOUSE_API_BASE_URL=https://www.powerhouseaffiliates.com/api/v1
```

Do not commit `.env`. It is ignored by this repository.

## 2. Run an example

### cURL

```bash
export POWERHOUSE_API_KEY="ph_live_YOUR_KEY"
bash curl/get-picks.sh
```

### Node.js

Requires Node.js 20 or later.

```bash
export POWERHOUSE_API_KEY="ph_live_YOUR_KEY"
node node/get-picks.mjs
```

### Python

Requires Python 3.11 or later.

```bash
python -m pip install -r python/requirements.txt
export POWERHOUSE_API_KEY="ph_live_YOUR_KEY"
python python/get_picks.py
```

Each example requests a small page of upcoming Soccer records, prints the response data, and retains the response `requestId` for operational investigation. Change the filters only to values enabled by your customer licence.

### Postman

Import both files from the [`postman`](postman) directory:

1. `PowerHouse Enterprise API.postman_collection.json`
2. `PowerHouse Enterprise.postman_environment.json`

Select the imported **PowerHouse Enterprise** environment, set `apiKey` to the server-only key issued during onboarding, and begin with **Service → Health check** followed by **Service → View licensed account**. The first list request stores a returned `pickId` and `nextCursor` for the subsequent examples.

The environment file deliberately contains no credential. Do not sync a populated API key into a public Postman workspace.

## API behavior

- Base URL: `https://www.powerhouseaffiliates.com/api/v1`
- Authentication: `Authorization: Bearer <server-only-key>`
- Picks route: `GET /picks`
- List pagination: opaque cursor in `page.nextCursor`
- Maximum page size: 200 records
- Success fields: `data`, `page`, and `requestId`
- Retry candidates: bounded retries for `429` and `503`
- Do not retry unchanged `400`, `401`, `403`, or `404` requests

Availability is subject to schedule, market availability, model quality gates, and the active customer licence.

## Documentation

- [15-minute API quickstart](https://www.powerhouseaffiliates.com/docs/api/quickstart)
- [API documentation](https://www.powerhouseaffiliates.com/docs/api)
- [Interactive API playground](https://www.powerhouseaffiliates.com/docs/api/playground)
- [Field dictionary](https://www.powerhouseaffiliates.com/docs/api/field-dictionary)
- [JSON Schema](https://www.powerhouseaffiliates.com/docs/api/field-dictionary/schema.json)
- [Book an enterprise technical demo](https://www.powerhouseaffiliates.com/contact?intent=demo)

## Licence and support

The examples are MIT licensed. Access to PowerHouse data and the production API is separately governed by the applicable customer agreement. For credential, entitlement, or delivery support, use the contact path specified during onboarding.

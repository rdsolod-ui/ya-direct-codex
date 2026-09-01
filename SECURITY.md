# Security policy

## Reporting a vulnerability

Use GitHub private vulnerability reporting for this repository. Do not open a
public issue containing credentials, OAuth tokens, cookies, advertiser/client
logins, account IDs, campaign exports, personal data or production payloads.

## Scope

The bundled documentation checker is read-only and does not use authenticated
Yandex endpoints. The skill does not require embedded credentials. Users are
responsible for storing API tokens in an approved secret manager and applying
least privilege to any external integration.

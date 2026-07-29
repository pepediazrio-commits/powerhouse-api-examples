# Security policy

## Never publish a PowerHouse API key

PowerHouse credentials are customer-specific, revocable bearer credentials. Keep them in an encrypted server-side secret manager and send them only in the `Authorization` header over HTTPS.

Do not commit credentials, place them in a URL, expose them to a browser or mobile client, or include them in logs and screenshots.

If a credential may have been exposed:

1. remove it from the affected system or repository;
2. contact the PowerHouse technical contact assigned during onboarding;
3. rotate the credential;
4. review access and application logs for unauthorized use.

## Reporting a vulnerability

Please report security issues privately through the enterprise contact path at:

https://www.powerhouseaffiliates.com/contact

Do not open a public GitHub issue containing an API key, customer payload, exploit, or sensitive operational detail.

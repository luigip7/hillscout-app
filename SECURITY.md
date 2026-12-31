# Security

🇬🇧 English · [🇮🇹 Italiano](SECURITY.it.md)

**Do not describe in a public issue** a flaw that could be used to harm users. If the *Security* tab of this repository shows *Report a vulnerability*, use that: it is private. Otherwise write to the person who invited you, or open an issue that says only that you have a flaw to report, without details.

Say which version you use (*Settings › About*), what happens and how to reproduce it. Remove your starting point and other personal data.

One person maintains HillScout in their spare time: there is no guaranteed time for an answer and no reward. Only the latest version is corrected.

What matters most: data that leave the phone without being listed in the [privacy policy](PRIVACY.md); files or answers from servers that make the app run code, or read or write outside its own space; access by other apps to saved climbs, starts or position.

## Checking an APK

Every official APK is signed with the same certificate. If the SHA-256 fingerprint is different from this one, do not install it (`apksigner verify --print-certs FILE.apk`):

```
142d5a8dd9e6b2bc51df4e5212a4af8af382778ee9e0f1ebef7d4befb1d235bd
```
